const CACHE_NAME = "aprax-v1.2-update-notice";
const PIN_CACHE_NAME = "aprax-update-preferences";
const PIN_REQUEST = new Request(new URL("./__aprax_pinned_cache__", self.location.href));
const BUILD_ID = "library-update-notice-20261215";
const RELEASED_AT = "2026-12-15T18:50:00Z";
const APP_FILES = [
  "./",
  "./index.html",
  "./manifest.json",
  "./aprax-icon.svg",
  "./study-guides.pdf"
];

async function getPinnedCacheName() {
  const cache = await caches.open(PIN_CACHE_NAME);
  const response = await cache.match(PIN_REQUEST);
  return response ? response.text() : null;
}

self.addEventListener("message", (event) => {
  if (event.data?.type === "GET_UPDATE_INFO") {
    event.source?.postMessage({ type: "UPDATE_INFO", buildId: BUILD_ID, releasedAt: RELEASED_AT });
  } else if (event.data?.type === "DEFER_UPDATE") {
    event.waitUntil((async () => {
      try {
        const cacheName = event.data.cacheName;
        if (event.data.buildId !== BUILD_ID
          || !cacheName?.startsWith("aprax-")
          || cacheName === PIN_CACHE_NAME
          || !(await caches.has(cacheName))) {
          throw new Error("The current offline copy is unavailable.");
        }
        const cache = await caches.open(PIN_CACHE_NAME);
        await cache.put(PIN_REQUEST, new Response(cacheName));
        event.source?.postMessage({ type: "UPDATE_DEFERRED" });
      } catch (error) {
        event.source?.postMessage({ type: "UPDATE_ERROR", message: String(error) });
      }
    })());
  } else if (event.data?.type === "ACTIVATE_UPDATE") {
    event.waitUntil((async () => {
      const pinnedCacheName = await getPinnedCacheName();
      const cache = await caches.open(PIN_CACHE_NAME);
      await cache.delete(PIN_REQUEST);
      if (pinnedCacheName && pinnedCacheName !== CACHE_NAME) {
        await caches.delete(pinnedCacheName);
      }
      if (event.data.alreadyActive) {
        event.source?.postMessage({ type: "UPDATE_READY" });
      } else {
        self.skipWaiting();
      }
    })());
  }
});

self.addEventListener("install", (event) => {
  event.waitUntil(caches.open(CACHE_NAME).then((cache) => cache.addAll(APP_FILES)));
});

self.addEventListener("activate", (event) => {
  event.waitUntil((async () => {
    const pinnedCacheName = await getPinnedCacheName();
    const names = await caches.keys();
    await Promise.all(names
      .filter((name) => name.startsWith("aprax-")
        && name !== CACHE_NAME
        && name !== PIN_CACHE_NAME
        && name !== pinnedCacheName)
      .map((name) => caches.delete(name)));
    await self.clients.claim();
  })());
});

self.addEventListener("fetch", (event) => {
  if (event.request.method !== "GET") return;
  event.respondWith((async () => {
    const requestUrl = new URL(event.request.url);
    const pinnedCacheName = await getPinnedCacheName();
    if (pinnedCacheName && requestUrl.origin === self.location.origin) {
      const pinnedCache = await caches.open(pinnedCacheName);
      const pinnedResponse = await pinnedCache.match(event.request);
      if (pinnedResponse) return pinnedResponse;
    }

    try {
      const response = await fetch(event.request);
      if (response.ok) {
        const responseCopy = response.clone();
        event.waitUntil(caches.open(CACHE_NAME).then((cache) => cache.put(event.request, responseCopy)));
      }
      return response;
    } catch (error) {
      const cachedResponse = await caches.match(event.request);
      if (cachedResponse) return cachedResponse;
      const offlinePage = await caches.match("./index.html");
      if (offlinePage) return offlinePage;
      throw error;
    }
  })());
});
