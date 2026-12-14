// ruta: templates/sw.js

const CACHE_NAME = 'robotica-anai-v4';
const STATIC_ASSETS = [
    '/static/icons/icono-192-192.png',
    '/static/icons/icono-512-512.png'
];

self.addEventListener('install', event => {
    console.log('[SW] Instalando Service Worker...');
    event.waitUntil(
        caches.open(CACHE_NAME).then(cache => {
            // Guardamos archivo por archivo. Si uno falla, no rompe el resto.
            return Promise.all(
                STATIC_ASSETS.map(url => {
                    return cache.add(url).catch(err => {
                        console.warn('[SW] Archivo ignorado en caché inicial:', url, err);
                    });
                })
            );
        })
    );
    self.skipWaiting();
});

self.addEventListener('activate', event => {
    console.log('[SW] Activando Service Worker y limpiando cachés...');
    event.waitUntil(
        caches.keys().then(cacheNames => {
            return Promise.all(
                cacheNames.map(cache => {
                    if (cache !== CACHE_NAME) {
                        return caches.delete(cache);
                    }
                })
            );
        })
    );
    return self.clients.claim();
});

self.addEventListener('fetch', event => {
    if (event.request.method !== 'GET' || !event.request.url.startsWith(self.location.origin)) return;

    event.respondWith(
        fetch(event.request)
            .then(networkResponse => {
                const responseClone = networkResponse.clone();
                caches.open(CACHE_NAME).then(cache => {
                    cache.put(event.request, responseClone);
                });
                return networkResponse;
            })
            .catch(error => {
                return caches.match(event.request).then(cachedResponse => {
                    if (cachedResponse) {
                        return cachedResponse;
                    }
                });
            })
    );
});