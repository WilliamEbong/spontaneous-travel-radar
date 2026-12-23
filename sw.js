"use strict";

const SHELL = "travel-radar-shell-dev";
const DATA = "travel-radar-data";
const SHELL_URLS = [
  "./",
  "index.html",
  "table.html",
  "site/style.css",
  "site/network.js",
  "site/app.js",
  "site/settings.js",
  "site/table.js",
  "site/manifest.webmanifest",
  "site/art/limb-960.jpg",
  "site/art/limb-1800.jpg",
  "site/fonts/cormorant-garamond-latin-wght-normal.woff2",
  "site/fonts/cormorant-garamond-latin-wght-italic.woff2",
  "site/fonts/libre-franklin-latin-wght-normal.woff2",
  "site/fonts/ibm-plex-mono-latin-400-normal.woff2",
  "site/icons/icon.svg",
  "site/icons/icon-192.png",
  "site/icons/icon-512.png",
  "site/icons/apple-touch-icon.png",
].map((path) => new URL(path, location.href).href);
const DATA_ROOTS = ["data/", "hits/"].map((path) => new URL(path, location.href).href);

async function installShell() {
  const cache = await caches.open(SHELL);
  await cache.addAll(SHELL_URLS.map((url) => new Request(url, { cache: "reload" })));
  await self.skipWaiting();
}

async function dropOldShells() {
  const names = await caches.keys();
  await Promise.all(names.filter((name) => name.startsWith("travel-radar-shell-") && name !== SHELL).map((name) => caches.delete(name)));
  await self.clients.claim();
}

async function shellFirst(request, url) {
  const cache = await caches.open(SHELL);
  return (await cache.match(url)) || fetch(request);
}

async function networkFirst(event, url) {
  const cache = await caches.open(DATA);
  const response = await fetch(event.request).catch(() => null);
  const isErrorPage = response?.headers.get("Content-Type")?.includes("text/html");
  if (response?.ok && !isErrorPage) event.waitUntil(cache.put(url, response.clone()).catch(() => {}));
  if (response && response.status < 500 && !isErrorPage) return response;
  const saved = await cache.match(url);
  if (!saved) return Response.error();
  const headers = new Headers(saved.headers);
  headers.set("X-Radar-Saved-Copy", "1");
  return new Response(saved.body, { headers });
}

self.addEventListener("install", (event) => event.waitUntil(installShell()));
self.addEventListener("activate", (event) => event.waitUntil(dropOldShells()));
self.addEventListener("fetch", (event) => {
  const { origin, pathname } = new URL(event.request.url);
  if (event.request.method !== "GET" || origin !== location.origin) return;
  const url = origin + pathname;
  if (SHELL_URLS.includes(url)) event.respondWith(shellFirst(event.request, url));
  else if (!pathname.endsWith(".json") && DATA_ROOTS.some((root) => url.startsWith(root))) event.respondWith(networkFirst(event, url));
});
