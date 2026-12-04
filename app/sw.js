/* Ear Lab service worker.
   Everything the app needs is precached on install, so it runs offline after the first visit.
   Requests are answered from the cache straight away and refreshed from the network in the
   background (stale-while-revalidate), so a deploy shows up on the next launch.
   Bump VERSION whenever you add, rename or remove a file in PRECACHE. */
const VERSION = "ear-lab-v6";
const PRECACHE = [
  "./",
  "manifest.webmanifest",
  "fonts/fonts.css",
  "fonts/archivo-0.woff2",
  "fonts/ibm-plex-mono-0.woff2",
  "fonts/ibm-plex-mono-1.woff2",
  "fonts/ibm-plex-sans-0.woff2",
  "icons/icon-192.png",
  "icons/icon-512.png",
  "icons/icon-maskable-512.png",
  "icons/apple-touch-icon.png",
  "icons/favicon-32.png"
];

self.addEventListener("install", event => {
  event.waitUntil(
    caches.open(VERSION).then(cache => cache.addAll(PRECACHE.map(u => new Request(u, { cache: "reload" }))))
  );
  // first install takes over at once; later versions wait for the page's "Update ready" button
  if (!self.registration.active) self.skipWaiting();
});

self.addEventListener("activate", event => {
  event.waitUntil((async () => {
    const keys = await caches.keys();
    await Promise.all(keys.filter(k => k !== VERSION).map(k => caches.delete(k)));
    await self.clients.claim();
  })());
});

self.addEventListener("message", event => {
  if (event.data === "skipWaiting") self.skipWaiting();
});

self.addEventListener("fetch", event => {
  const req = event.request;
  if (req.method !== "GET") return;
  const url = new URL(req.url);
  if (url.origin !== self.location.origin) return;

  event.respondWith((async () => {
    const cache = await caches.open(VERSION);
    // any navigation inside the scope (with or without query string) gets the app shell
    const key = req.mode === "navigate" ? "./" : req;
    const cached = await cache.match(key, { ignoreSearch: req.mode === "navigate" });
    const network = fetch(req).then(res => {
      if (res && res.ok && res.type === "basic" && !res.redirected) cache.put(key, res.clone());
      return res;
    }).catch(() => null);
    if (cached) { event.waitUntil(network); return cached; }
    const res = await network;
    return res || new Response("Offline and not cached yet.", { status: 503, headers: { "Content-Type": "text/plain" } });
  })());
});
