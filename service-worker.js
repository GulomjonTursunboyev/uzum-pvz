// Uzum PVZ Checker — Service Worker
// Strategiya:
//   - data/tiles/{z}/{x}/{y}.pbf yo'q bo'lsa → online (api-wms.uzum.uz) ga o'tkazadi
//   - GeoJSON 1072 PVZ lokal birinchi, online fallback
//   - OSM tile va statik fayllar — cache-first
const CACHE_NAME = 'uzum-pvz-v4';
const TILE_CACHE = 'uzum-pvz-tiles-v4';

const STATIC_ASSETS = [
  './',
  './index.html',
  './manifest.json',
  './data/uzum-pvz-data.json',
  './data/uzum-delivery-points.geojson',
  'https://unpkg.com/maplibre-gl@4.7.1/dist/maplibre-gl.css',
  'https://unpkg.com/maplibre-gl@4.7.1/dist/maplibre-gl.js',
  'https://fonts.googleapis.com/css2?family=Manrope:wght@400;600;700;800&family=JetBrains+Mono:wght@500;700&display=swap'
];

const UZUM_ONLINE_BASE = 'https://api-wms.uzum.uz/franchise/api/v1/map/locations';

self.addEventListener('install', (event) => {
  event.waitUntil(
    caches.open(CACHE_NAME).then((cache) =>
      cache.addAll(STATIC_ASSETS).catch(() => {})
    )
  );
  self.skipWaiting();
});

self.addEventListener('activate', (event) => {
  event.waitUntil(
    caches.keys().then((keys) =>
      Promise.all(keys.filter(k => k !== CACHE_NAME && k !== TILE_CACHE).map(k => caches.delete(k)))
    )
  );
  self.clients.claim();
});

self.addEventListener('fetch', (event) => {
  if (event.request.method !== 'GET') return;
  const url = event.request.url;

  // LOKAL TILE PBF — birinchi mahalliy, yo'q bo'lsa online'ga fallback
  if (url.includes('/data/tiles/') && url.endsWith('.pbf')) {
    event.respondWith(handleTile(event.request));
    return;
  }

  // Xarita tile'lari + boshqa statik — cache-first
  if (url.includes('tile.openstreetmap.org') ||
      url.includes('maps.2gis.com') ||
      url.includes('arcgisonline.com') ||
      url.includes('unpkg.com') ||
      url.includes('fonts.g')) {
    event.respondWith(cacheFirst(event.request, TILE_CACHE));
    return;
  }

  // Boshqalar — cache-first
  event.respondWith(cacheFirst(event.request, CACHE_NAME));
});

// Tile uchun maxsus strategiya: lokal → online fallback → cache
async function handleTile(request) {
  // 1) Lokal tile (HTTP server beradi)
  try {
    const localResp = await fetch(request);
    if (localResp.ok) return localResp;
  } catch (e) {}

  // 2) Lokal yo'q → cache dan ko'rish
  const cached = await caches.match(request);
  if (cached) return cached;

  // 3) Online Uzum API'ga fallback
  // /data/tiles/{z}/{x}/{y}.pbf → online /v1/map/locations/{z}/{x}/{y}
  const m = request.url.match(/\/data\/tiles\/(\d+)\/(\d+)\/(\d+)\.pbf$/);
  if (m) {
    const [, z, x, y] = m;
    try {
      const onlineUrl = `${UZUM_ONLINE_BASE}/${z}/${x}/${y}`;
      const onlineResp = await fetch(onlineUrl, { mode: 'cors' });
      if (onlineResp.ok) {
        // Cache uchun klon (kelajakda offline'da ham ishlasin)
        const cache = await caches.open(TILE_CACHE);
        cache.put(request, onlineResp.clone()).catch(() => {});
        return onlineResp;
      }
    } catch (e) {}
  }

  // Hech qaysisi ishlamadi — 204 No Content qaytaramiz (MapLibre tinch tomon o'tadi)
  return new Response('', { status: 204, statusText: 'No tile' });
}

async function cacheFirst(request, cacheName) {
  const cached = await caches.match(request);
  if (cached) return cached;
  try {
    const resp = await fetch(request);
    if (resp.ok) {
      const cache = await caches.open(cacheName);
      cache.put(request, resp.clone()).catch(() => {});
    }
    return resp;
  } catch (e) {
    return cached || new Response('', { status: 504 });
  }
}

// ============ NOTIFICATIONS ============
// Sahifadan kelgan notification so'rovi (iOS Safari fallback)
self.addEventListener('message', (event) => {
  if (event.data?.type === 'show-notification') {
    const { title, body, icon } = event.data;
    self.registration.showNotification(title, {
      body, icon: icon || './icons/icon-192.png',
      badge: './icons/icon-192.png',
      tag: 'uzum-new-pvz',
      renotify: true
    });
  }
});

// Notification bosilganda — ilovani ochish
self.addEventListener('notificationclick', (event) => {
  event.notification.close();
  event.waitUntil(
    self.clients.matchAll({ type: 'window' }).then((clients) => {
      for (const client of clients) {
        if (client.url.includes(self.location.origin)) {
          client.focus();
          client.postMessage({ type: 'open-new-modal' });
          return;
        }
      }
      return self.clients.openWindow('./index.html?new=1');
    })
  );
});

// ============ PERIODIC BACKGROUND SYNC ============
// Chrome PWA — har 6 soatda yangi PVZ tekshirish
const UZUM_DELIVERY_POINTS = 'https://api-wms.uzum.uz/franchise/api/v1/map/delivery_points';

self.addEventListener('periodicsync', (event) => {
  if (event.tag === 'check-new-pvz') {
    event.waitUntil(backgroundCheckNewPvz());
  }
});

// Manual ham trigger qilish mumkin
self.addEventListener('sync', (event) => {
  if (event.tag === 'check-new-pvz') {
    event.waitUntil(backgroundCheckNewPvz());
  }
});

async function backgroundCheckNewPvz() {
  try {
    const resp = await fetch(UZUM_DELIVERY_POINTS, { cache: 'no-store' });
    const data = await resp.json();
    const latestCount = (data.features || []).length;

    // IndexedDB ishlashi qiyin SW da, shuning uchun cache API ishlatamiz
    const cache = await caches.open('pvz-snapshots');
    const oldResp = await cache.match('snapshot');
    const oldData = oldResp ? await oldResp.json() : null;

    // Saqlash
    await cache.put('snapshot', new Response(JSON.stringify({
      ts: Date.now(),
      count: latestCount
    })));

    if (oldData && latestCount > oldData.count) {
      const newCount = latestCount - oldData.count;
      await self.registration.showNotification('🆕 Yangi Uzum PVZ!', {
        body: `O'zbekistonda ${newCount} ta yangi PVZ ochildi (jami ${latestCount})`,
        icon: './icons/icon-192.png',
        badge: './icons/icon-192.png',
        tag: 'uzum-new-pvz',
        renotify: true
      });
    }
  } catch (e) {
    console.warn('Background sync xato:', e);
  }
}
