"use strict";

const SCAN_FILES = {
  latest: "data/latest.json",
  series: "data/series.json",
  hits: "hits/index.json",
  digests: "data/digests/index.json",
  history: "data/history/index.json",
};
const DATA_CACHE = "travel-radar-data";
const SAVED_SCAN = "saved-scan.json";
const SAVED_COPY = "X-Radar-Saved-Copy";
const REQUEST_LIMIT_MS = 20 * 1000;
const RECHECK_MS = 10 * 60 * 1000;
const RETRY_MS = 15 * 1000;
const CONFIRM_MS = 3 * 1000;
const OUTDATED_AFTER_MS = 30 * 60 * 1000;

const openedAt = Date.now();
const requestedTexts = new Set();
let showingSaved = false;
let connectionLost = false;
let shownScan = null;
let failedChecks = 0;
let checking = false;
let checkTimer = 0;
let reloadDue = false;
let hasUnsavedWork = () => false;
let onConnectionChange = () => {};

const fetchPublished = (path) => fetch(path, { cache: "no-store", signal: AbortSignal.timeout(REQUEST_LIMIT_MS) });

async function fetchJSON(path) {
  const response = await fetchPublished(path);
  if (!response.ok) throw Object.assign(new Error(`${path}: ${response.status}`), { status: response.status });
  return response.json();
}

async function fetchScan() {
  const names = Object.keys(SCAN_FILES);
  const files = await Promise.all(names.map((name) => fetchJSON(SCAN_FILES[name])));
  const scan = Object.fromEntries(names.map((name, i) => [name, files[i]]));
  const complete = !Number.isNaN(Date.parse(scan.latest?.scan_ts)) && scan.series && [scan.hits, scan.digests, scan.history].every(Array.isArray);
  if (!complete) throw new Error("The published scan is incomplete.");
  return scan;
}

async function saveScan(scan) {
  try { await (await caches.open(DATA_CACHE)).put(SAVED_SCAN, new Response(JSON.stringify(scan))); } catch { return; }
}
async function savedScan() {
  try { return await (await (await caches.open(DATA_CACHE)).match(SAVED_SCAN)).json(); } catch { return null; }
}

async function loadScan() {
  let scan, nothingPublished = false;
  try {
    scan = await fetchScan();
    saveScan(scan);
  } catch (error) {
    nothingPublished = error.status === 404 && error.message.startsWith(SCAN_FILES.latest);
    scan = await savedScan();
    showingSaved = Boolean(scan);
  }
  shownScan = scan && JSON.stringify(scan);
  scheduleCheck(scan && !showingSaved ? RECHECK_MS : RETRY_MS);
  return { scan, nothingPublished };
}

async function readText(path) {
  requestedTexts.add(path);
  try {
    const response = await fetchPublished(path);
    return { text: response.ok ? await response.text() : null, saved: response.headers.has(SAVED_COPY) };
  } catch { return { text: null, saved: false }; }
}
const getText = async (path) => (await readText(path)).text;

function mayReload() {
  return document.visibilityState === "visible" && !document.querySelector("dialog[open]") && !hasUnsavedWork();
}
function reloadWhenFree() {
  reloadDue = true;
  if (mayReload()) location.reload();
}

function setConnectionLost(lost) {
  if (connectionLost === lost) return;
  connectionLost = lost;
  onConnectionChange();
}

function scheduleCheck(delay) {
  clearTimeout(checkTimer);
  checkTimer = setTimeout(checkForNewerScan, delay);
}

async function checkForNewerScan() {
  if (checking || document.visibilityState !== "visible") return;
  checking = true;
  let nextCheck = RECHECK_MS;
  try {
    const scan = await fetchScan();
    failedChecks = 0;
    if (reloadDue || showingSaved || JSON.stringify(scan) !== shownScan) {
      await saveScan(scan);
      nextCheck = RETRY_MS;
      reloadWhenFree();
    } else setConnectionLost(false);
  } catch {
    failedChecks += 1;
    nextCheck = failedChecks === 1 ? CONFIRM_MS : RETRY_MS;
    if (failedChecks > 1 && shownScan && !showingSaved) {
      setConnectionLost(true);
      if (Date.now() - openedAt > OUTDATED_AFTER_MS) reloadWhenFree();
    }
  } finally {
    checking = false;
    scheduleCheck(nextCheck);
  }
}

document.addEventListener("visibilitychange", checkForNewerScan);
document.addEventListener("close", () => { if (reloadDue) reloadWhenFree(); }, true);

if ("serviceWorker" in navigator) {
  if (!navigator.serviceWorker.controller) {
    navigator.serviceWorker.addEventListener("controllerchange", () => requestedTexts.forEach(readText), { once: true });
  }
  navigator.serviceWorker.register("sw.js");
}
