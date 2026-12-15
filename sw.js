const CACHE_NAME = "aprax-v1.2-update-notice";
const BUILD_ID = "library-update-notice-20261215";
const RELEASED_AT = "2026-12-15T18:50:00Z";
const APP_FILES = [
  "./",
  "./index.html",
  "./manifest.json",
  "./aprax-icon.svg",
  "./study-guides.pdf"
];

self.addEventListener("install", (event) => {
  event.waitUntil(caches.open(CACHE_NAME).then((cache) => cache.addAll(APP_FILES)));
});

self.addEventListener("message", (event) => {
  if (event.data?.type === "GET_UPDATE_INFO") {
    event.source?.postMessage({ type: "UPDATE_INFO", buildId: BUILD_ID, releasedAt: RELEASED_AT });
  } else if (event.data?.type === "ACTIVATE_UPDATE") {
    self.skipWaiting();
  }
});

self.addEventListener("activate", (event) => {
  event.waitUntil(
    caches.keys().then((names) =>
      Promise.all(names.filter((name) => name !== CACHE_NAME).map((name) => caches.delete(name)))
    )
  );
  self.clients.claim();
});

self.addEventListener("fetch", (event) => {
  if (event.request.method !== "GET") return;
  event.respondWith(
    fetch(event.request)
      .then((response) => {
        if (response.ok) {
          const copy = response.clone();
          caches.open(CACHE_NAME).then((cache) => cache.put(event.request, copy));
        }
        return response;
      })
      .catch(() => caches.match(event.request).then((cached) => cached || caches.match("./index.html")))
  );
});
