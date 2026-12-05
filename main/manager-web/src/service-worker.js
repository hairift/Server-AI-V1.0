/* global self, workbox */

// Service WorkerProses
self.addEventListener('message', (event) => {
  if (event.data && event.data.type === 'SKIP_WAITING') {
    self.skipWaiting();
  }
});

// CDNDaftar
const CDN_CSS = [
  'https://unpkg.com/element-ui@2.15.14/lib/theme-chalk/index.css',
  'https://cdnjs.cloudflare.com/ajax/libs/normalize/8.0.1/normalize.min.css'
];

const CDN_JS = [
  'https://unpkg.com/vue@2.6.14/dist/vue.min.js',
  'https://unpkg.com/vue-router@3.6.5/dist/vue-router.min.js',
  'https://unpkg.com/vuex@3.6.2/dist/vuex.min.js',
  'https://unpkg.com/element-ui@2.15.14/lib/index.js',
  'https://unpkg.com/axios@0.27.2/dist/axios.min.js',
  'https://unpkg.com/opus-decoder@0.7.7/dist/opus-decoder.min.js'
];

// Service Workermanifest
const manifest = self.__WB_MANIFEST || [];

// AktifCDN
const isCDNEnabled = manifest.some(entry => 
  entry.url === 'cdn-mode' && entry.revision === 'enabled'
);

console.log(`Service Worker Inisialisasi, CDN: ${isCDNEnabled ? 'Aktif' : 'Nonaktif'}`);

// workbox
importScripts('https://storage.googleapis.com/workbox-cdn/releases/7.0.0/workbox-sw.js');
workbox.setConfig({ debug: false });

// Aktifkanworkbox
workbox.core.skipWaiting();
workbox.core.clientsClaim();

// Cache
const OFFLINE_URL = '/offline.html';
workbox.precaching.precacheAndRoute([
  { url: OFFLINE_URL, revision: null }
]);

// Proses, Pesan
self.addEventListener('install', event => {
  if (isCDNEnabled) {
 console.log('Service Worker , CacheCDN');
  } else {
 console.log('Service Worker , CDNNonaktif, Cache');
  }
  
 // Cache
  event.waitUntil(
    caches.open('offline-cache').then((cache) => {
      return cache.add(OFFLINE_URL);
    })
  );
});

// Proses
self.addEventListener('activate', event => {
 console.log('Service Worker , ');
  
 // Cache
  event.waitUntil(
    caches.keys().then(cacheNames => {
      return Promise.all(
        cacheNames.filter(cacheName => {
 // Cache
          return cacheName.startsWith('workbox-') && !workbox.core.cacheNames.runtime.includes(cacheName);
        }).map(cacheName => {
          return caches.delete(cacheName);
        })
      );
    })
  );
});

// fetch, CDNCache
self.addEventListener('fetch', event => {
 // AktifCDNCDNCache
  if (isCDNEnabled) {
    const url = new URL(event.request.url);
    
 // CDN, Cache
    if ([...CDN_CSS, ...CDN_JS].includes(url.href)) {
 // fetch, 
 console.log(`PermintaanCDN: ${url.href}`);
    }
  }
});

// CDNCacheCDN
if (isCDNEnabled) {
 // CacheCDNCSS
  workbox.routing.registerRoute(
    ({ url }) => CDN_CSS.includes(url.href),
    new workbox.strategies.CacheFirst({
      cacheName: 'cdn-stylesheets',
      plugins: [
        new workbox.expiration.ExpirationPlugin({
 maxAgeSeconds: 365 * 24 * 60 * 60, // 1Cache
 maxEntries: 10, // Cache10CSSBerkas
        }),
        new workbox.cacheableResponse.CacheableResponsePlugin({
 statuses: [0, 200], // CacheBerhasilRespons
        }),
      ],
    })
  );

 // CacheCDNJS
  workbox.routing.registerRoute(
    ({ url }) => CDN_JS.includes(url.href),
    new workbox.strategies.CacheFirst({
      cacheName: 'cdn-scripts',
      plugins: [
        new workbox.expiration.ExpirationPlugin({
 maxAgeSeconds: 365 * 24 * 60 * 60, // 1Cache
 maxEntries: 20, // Cache20JSBerkas
        }),
        new workbox.cacheableResponse.CacheableResponsePlugin({
 statuses: [0, 200], // CacheBerhasilRespons
        }),
      ],
    })
  );
}

// AktifCDN, Cache
workbox.routing.registerRoute(
  /\.(?:js|css|png|jpg|jpeg|svg|gif|ico|woff|woff2|eot|ttf|otf)$/,
  new workbox.strategies.StaleWhileRevalidate({
    cacheName: 'static-resources',
    plugins: [
      new workbox.expiration.ExpirationPlugin({
 maxAgeSeconds: 7 * 24 * 60 * 60, // 7Cache
 maxEntries: 50, // Cache50Berkas
      }),
    ],
  })
);

// CacheHTML
workbox.routing.registerRoute(
  /\.html$/,
  new workbox.strategies.NetworkFirst({
    cacheName: 'html-cache',
    plugins: [
      new workbox.expiration.ExpirationPlugin({
 maxAgeSeconds: 1 * 24 * 60 * 60, // 1Cache
 maxEntries: 10, // Cache10HTMLBerkas
      }),
    ],
  })
);

// - Proses
workbox.routing.setCatchHandler(async ({ event }) => {
 // PermintaanTipeDefault
  switch (event.request.destination) {
    case 'document':
 // Permintaan, 
      return caches.match(OFFLINE_URL);
    default:
 // PermintaanKesalahan
      return Response.error();
  }
}); 