package mrgreat.modules.knowledge.rag;

import java.util.HashMap;
import java.util.Map;
import java.util.Set;
import java.util.concurrent.ConcurrentHashMap;

import lombok.extern.slf4j.Slf4j;
import mrgreat.common.exception.ErrorCode;
import mrgreat.common.exception.RenException;

/**
 * Basis Pengetahuan
 * BuatTipeBasis PengetahuanAPI
 */
@Slf4j
public class KnowledgeBaseAdapterFactory {

 // DaftarTipe
    private static final Map<String, Class<? extends KnowledgeBaseAdapter>> adapterRegistry = new HashMap<>();

 // Cache
    private static final Map<String, KnowledgeBaseAdapter> adapterCache = new ConcurrentHashMap<>();

 // Cache, (Issue 9)
    private static final int MAX_CACHE_SIZE = 50;

    static {
 // DaftarTipe
        registerAdapter("ragflow", mrgreat.modules.knowledge.rag.impl.RAGFlowAdapter.class);
 // DaftarTipe
    }

    /**
 * DaftarTipe
     * 
 * @param adapterType Tipe
 * @param adapterClass 
     */
    public static void registerAdapter(String adapterType, Class<? extends KnowledgeBaseAdapter> adapterClass) {
        if (adapterRegistry.containsKey(adapterType)) {
 log.warn("Tipe '{}' , ", adapterType);
        }
        adapterRegistry.put(adapterType, adapterClass);
 log.info("DaftarTipe: {} -> {}", adapterType, adapterClass.getSimpleName());
    }

    /**
 * Ambil
     * 
 * @param adapterType Tipe
 * @param config KonfigurasiParameter
 * @return 
     */
    public static KnowledgeBaseAdapter getAdapter(String adapterType, Map<String, Object> config) {
        String cacheKey = buildCacheKey(adapterType, config);

 // Cache
        if (adapterCache.containsKey(cacheKey)) {
 log.debug("CacheAmbil: {}", cacheKey);
            return adapterCache.get(cacheKey);
        }

 // Buat
        KnowledgeBaseAdapter adapter = createAdapter(adapterType, config);

 // Cache ()
        if (adapterCache.size() >= MAX_CACHE_SIZE) {
 log.warn("Cache ({}), ", MAX_CACHE_SIZE);
 // Proses: , LRU
            adapterCache.clear();
        }

        adapterCache.put(cacheKey, adapter);
 log.info("BuatCache: {}", cacheKey);

        return adapter;
    }

    /**
 * Ambil(Konfigurasi)
     * 
 * @param adapterType Tipe
 * @return 
     */
    public static KnowledgeBaseAdapter getAdapter(String adapterType) {
        return getAdapter(adapterType, null);
    }

    /**
 * AmbilDaftarTipe
     * 
 * @return Tipe
     */
    public static Set<String> getRegisteredAdapterTypes() {
        return adapterRegistry.keySet();
    }

    /**
 * TipeDaftar
     * 
 * @param adapterType Tipe
 * @return Daftar
     */
    public static boolean isAdapterTypeRegistered(String adapterType) {
        return adapterRegistry.containsKey(adapterType);
    }

    /**
 * Cache
     */
    public static void clearCache() {
        int cacheSize = adapterCache.size();
        adapterCache.clear();
 log.info("Cache, {} ", cacheSize);
    }

    /**
 * TipeCache
     * 
 * @param adapterType Tipe
     */
    public static void removeCacheByType(String adapterType) {
        int removedCount = 0;
        for (String cacheKey : adapterCache.keySet()) {
            if (cacheKey.startsWith(adapterType + "@")) {
                adapterCache.remove(cacheKey);
                removedCount++;
            }
        }
 log.info("Tipe '{}' Cache, {} ", adapterType, removedCount);
    }

    /**
 * AmbilStatus
     * 
 * @return Status
     */
    public static Map<String, Object> getFactoryStatus() {
        Map<String, Object> status = new HashMap<>();
        status.put("registeredAdapterTypes", adapterRegistry.keySet());
        status.put("cachedAdapterCount", adapterCache.size());
        status.put("cacheKeys", adapterCache.keySet());
        return status;
    }

    /**
 * Buat
     * 
 * @param adapterType Tipe
 * @param config KonfigurasiParameter
 * @return 
     */
    private static KnowledgeBaseAdapter createAdapter(String adapterType, Map<String, Object> config) {
        if (!adapterRegistry.containsKey(adapterType)) {
            throw new RenException(ErrorCode.RAG_ADAPTER_TYPE_NOT_SUPPORTED,
 "tidak didukungTipe: " + adapterType);
        }

        try {
            Class<? extends KnowledgeBaseAdapter> adapterClass = adapterRegistry.get(adapterType);
            KnowledgeBaseAdapter adapter = adapterClass.getDeclaredConstructor().newInstance();

 // Inisialisasi
            if (config != null) {
                adapter.initialize(config);

 // VerifikasiKonfigurasi
                if (!adapter.validateConfig(config)) {
                    throw new RenException(ErrorCode.RAG_CONFIG_VALIDATION_FAILED,
 "KonfigurasiVerifikasiGagal: " + adapterType);
                }
            }

 log.info("BerhasilBuat: {}", adapterType);
            return adapter;

        } catch (Exception e) {
 log.error("BuatGagal: {}", adapterType, e);
            throw new RenException(ErrorCode.RAG_ADAPTER_CREATION_FAILED,
 "BuatGagal: " + adapterType + ", Kesalahan: " + e.getMessage());
        }
    }

    /**
 * Cache
     * 
 * @param adapterType Tipe
 * @param config KonfigurasiParameter
 * @return Cache
     */
    private static String buildCacheKey(String adapterType, Map<String, Object> config) {
        if (config == null || config.isEmpty()) {
            return adapterType + "@default";
        }

 // KonfigurasiParameterCache
        StringBuilder keyBuilder = new StringBuilder(adapterType + "@");

 // KonfigurasiCache
        int configHash = config.hashCode();
        keyBuilder.append(configHash);

        return keyBuilder.toString();
    }
}