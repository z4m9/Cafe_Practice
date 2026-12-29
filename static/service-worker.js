const CACHE_NAME = "practice-cafe-v1";

const ASSETS = [
    "/",
    "/menu",
    "/contact",
    "/static/style.css",
    "/static/manifest.json",
    "/static/register-sw.js",
    "/static/icons/icon-192.png",
    "/static/icons/icon-512.png"
];

self.addEventListener("install", (event) => {
    event.waitUntil(
        caches.open(CACHE_NAME)
            .then((cache) => {
                return cache.addAll(ASSETS);
            })
    );
});

self.addEventListener("activate", (event) => {
    event.waitUntil(
        caches.keys().then((cacheNames) => {
            return Promise.all(
                cacheNames
                    .filter((name) =>
                        name.startsWith("practice-cafe-") &&
                        name !== CACHE_NAME
                    )
                    .map((name) => caches.delete(name))
            );
        })
    );
});

self.addEventListener("fetch", (event) => {
    const request = event.request;
    const url = new URL(request.url);

    // Leave API requests, non-GET requests and
    // external resources to the network.
    if (
        request.method !== "GET" ||
        url.origin !== self.location.origin ||
        url.pathname.startsWith("/api/")
    ) {
        return;
    }

    // Apply caching only to selected resources.
    if (!ASSETS.includes(url.pathname)) {
        return;
    }

    // Check the cache before using the network.
    event.respondWith(
        caches.open(CACHE_NAME)
            .then((cache) => cache.match(request))
            .then((cachedResponse) => {
                return cachedResponse || fetch(request);
            })
    );
});
