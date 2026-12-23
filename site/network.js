"use strict";

const REOPEN_AFTER_MS = 30 * 60 * 1000;
const openedAt = Date.now();
const requestedPaths = new Set();
let offline = false;

async function readPublished(path, format) {
  requestedPaths.add(path);
  let response;
  try {
    response = await fetch(path, { cache: "no-store" });
  } catch {
    offline = true;
    return null;
  }
  if (response.headers.has("X-Radar-Saved-Copy")) offline = true;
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

function refreshOutdatedPage() {
  const outdated = offline || Date.now() - openedAt > REOPEN_AFTER_MS;
  if (outdated && document.visibilityState === "visible" && !document.querySelector("dialog[open]")) location.reload();
}
document.addEventListener("visibilitychange", refreshOutdatedPage);
window.addEventListener("online", refreshOutdatedPage);
