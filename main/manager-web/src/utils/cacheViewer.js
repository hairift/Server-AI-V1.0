/**
 * Cache - CDNService WorkerCache
 */

/**
 * AmbilService WorkerCacheNama
 * @returns {Promise<string[]>} CacheNamaDaftar
 */
export const getCacheNames = async () => {
  if (!('caches' in window)) {
    return [];
  }
  
  try {
    return await caches.keys();
  } catch (error) {
 console.error('AmbilCacheNamaGagal:', error);
    return [];
  }
};

/**
 * AmbilCacheURL
 * @param {string} cacheName CacheNama
 * @returns {Promise<string[]>} CacheURLDaftar
 */
export const getCacheUrls = async (cacheName) => {
  if (!('caches' in window)) {
    return [];
  }
  
  try {
    const cache = await caches.open(cacheName);
    const requests = await cache.keys();
    return requests.map(request => request.url);
  } catch (error) {
 console.error(`AmbilCache ${cacheName} URLGagal:`, error);
    return [];
  }
};

/**
 * URLCache
 * @param {string} url URL
 * @returns {Promise<boolean>} Tersimpan di cache
 */
export const isUrlCached = async (url) => {
  if (!('caches' in window)) {
    return false;
  }
  
  try {
    const cacheNames = await getCacheNames();
    for (const cacheName of cacheNames) {
      const cache = await caches.open(cacheName);
      const match = await cache.match(url);
      if (match) {
        return true;
      }
    }
    return false;
  } catch (error) {
 console.error(`URL ${url} CacheGagal:`, error);
    return false;
  }
};

/**
 * AmbilCDNCacheStatus
 * @returns {Promise<Object>} CacheStatus
 */
export const checkCdnCacheStatus = async () => {
 // CDNCache
  const cdnCaches = ['cdn-stylesheets', 'cdn-scripts'];
  const results = {
    css: [],
    js: [],
    totalCached: 0,
    totalNotCached: 0
  };
  
  for (const cacheName of cdnCaches) {
    try {
      const urls = await getCacheUrls(cacheName);
      
 // CSSJS
      for (const url of urls) {
        if (url.endsWith('.css')) {
          results.css.push({ url, cached: true });
        } else if (url.endsWith('.js')) {
          results.js.push({ url, cached: true });
        }
        results.totalCached++;
      }
    } catch (error) {
 console.error(`Ambil ${cacheName} CacheGagal:`, error);
    }
  }
  
  return results;
};

/**
 * Service WorkerCache
 * @returns {Promise<boolean>} Berhasil
 */
export const clearAllCaches = async () => {
  if (!('caches' in window)) {
    return false;
  }
  
  try {
    const cacheNames = await getCacheNames();
    for (const cacheName of cacheNames) {
      await caches.delete(cacheName);
    }
    return true;
  } catch (error) {
 console.error('CacheGagal:', error);
    return false;
  }
};

/**
 * CacheStatus
 */
export const logCacheStatus = async () => {
 console.group('Service Worker CacheStatus');
  
  const cacheNames = await getCacheNames();
 console.log('Cache:', cacheNames);
  
  for (const cacheName of cacheNames) {
    const urls = await getCacheUrls(cacheName);
 console.group(`Cache: ${cacheName} (${urls.length} )`);
    urls.forEach(url => console.log(url));
    console.groupEnd();
  }
  
  console.groupEnd();
  return cacheNames.length > 0;
}; 