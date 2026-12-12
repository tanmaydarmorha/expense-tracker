// Offline support: serve the app from the cache, refresh the cache in the background.
// Bump VERSION whenever any app file changes so phones pick up the update.
const VERSION = 'expenses-v2';
const ASSETS = ['./', './index.html', './manifest.webmanifest', './icon-180.png', './icon-192.png', './icon-512.png'];

self.addEventListener('install', e => {
  // cache:'reload' skips the browser's HTTP cache so a new version never stores stale files.
  e.waitUntil(caches.open(VERSION)
    .then(c => c.addAll(ASSETS.map(u => new Request(u, { cache: 'reload' }))))
    .then(() => self.skipWaiting()));
});

self.addEventListener('activate', e => {
  e.waitUntil(
    caches.keys()
      .then(keys => Promise.all(keys.filter(k => k !== VERSION).map(k => caches.delete(k))))
      .then(() => self.clients.claim())
  );
});

self.addEventListener('fetch', e => {
  const req = e.request;
  if (req.method !== 'GET' || new URL(req.url).origin !== location.origin) return;
  const cacheP = caches.open(VERSION);
  const network = cacheP.then(cache => fetch(req, { cache: 'no-cache' }).then(res => {
    if (res && res.ok && !res.redirected) return cache.put(req, res.clone()).then(() => res);
    return res;
  })).catch(() => undefined);
  e.waitUntil(network);  // keep the worker alive until the background refresh is stored
  e.respondWith(
    cacheP.then(async cache => {
      const cached = await cache.match(req, { ignoreSearch: true }) ||
        (req.mode === 'navigate' ? await cache.match('./index.html') : undefined);
      return cached || network.then(r => r || new Response('Offline', { status: 503 }));
    })
  );
});
