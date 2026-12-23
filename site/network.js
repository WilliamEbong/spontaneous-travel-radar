"use strict";

const LATEST_SCAN = "data/latest.json";
const SAVED_COPY = "X-Radar-Saved-Copy";
const REOPEN_AFTER_MS = 30 * 60 * 1000;
const RECHECK_MS = 15 * 1000;
const openedAt = Date.now();
const requestedPaths = new Set();
let offline = false;
let resumed = false;
let loadedPublication = null;
let hasUnsavedWork = () => false;

async function readPublished(path, format) {
  requestedPaths.add(path);
  let response;
  try {
    response = await fetch(path, { cache: "no-store" });
  } catch {
    offline = true;
    return null;
  }
  if (response.headers.has(SAVED_COPY)) offline = true;
  if (path === LATEST_SCAN) loadedPublication = response.headers.get("Last-Modified");
  if (!response.ok) return null;
  try { return await response[format](); } catch { return null; }
}
const getJSON = (path) => readPublished(path, "json");
const getText = (path) => readPublished(path, "text");

function saveFirstVisitForOffline() {
  for (const path of requestedPaths) fetch(path, { cache: "no-store" }).catch(() => {});
}

if ("serviceWorker" in navigator) {
  if (!navigator.serviceWorker.controller) {
    navigator.serviceWorker.addEventListener("controllerchange", saveFirstVisitForOffline, { once: true });
  }
  navigator.serviceWorker.register("sw.js");
}

async function currentPublication() {
  try {
    const response = await fetch(LATEST_SCAN, { cache: "no-store" });
    return response.headers.has(SAVED_COPY) ? null : response.headers.get("Last-Modified");
  } catch { return null; }
}

function mayReload() {
  return document.visibilityState === "visible" && !document.querySelector("dialog[open]") && !hasUnsavedWork();
}

async function refreshOutdatedPage() {
  if (!(resumed || offline) || !mayReload()) return;
  const published = await currentPublication();
  const unreachable = published === null;
  const openedLongAgo = Date.now() - openedAt > REOPEN_AFTER_MS;
  const outdated = unreachable ? openedLongAgo && !offline : openedLongAgo || offline || published !== loadedPublication;
  if (!outdated) resumed = unreachable;
  else if (mayReload()) location.reload();
}

document.addEventListener("visibilitychange", () => {
  if (document.visibilityState === "visible") resumed = true;
  refreshOutdatedPage();
});
document.addEventListener("close", refreshOutdatedPage, true);
setInterval(refreshOutdatedPage, RECHECK_MS);
