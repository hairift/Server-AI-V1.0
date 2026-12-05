//Konfigurasi
import Api from "@/apis/api";
import store from "@/store";

class FeatureManager {
    constructor() {
        this.defaultFeatures = {
            voiceprintRecognition: {
                name: 'feature.voiceprintRecognition.name',
                enabled: false,
                description: 'feature.voiceprintRecognition.description'
            },
            voiceClone: {
                name: 'feature.voiceClone.name',
                enabled: false,
                description: 'feature.voiceClone.description'
            },
            knowledgeBase: {
                name: 'feature.knowledgeBase.name',
                enabled: false,
                description: 'feature.knowledgeBase.description'
            },
            mcpAccessPoint: {
                name: 'feature.mcpAccessPoint.name',
                enabled: false,
                description: 'feature.mcpAccessPoint.description'
            },
            vad: {
                name: 'feature.vad.name',
                enabled: false,
                description: 'feature.vad.description'
            },
            asr: {
                name: 'feature.asr.name',
                enabled: false,
                description: 'feature.asr.description'
            },
            addressBook: {
                name: 'feature.addressBook.name',
                enabled: false,
                description: 'feature.addressBook.description'
            }
        };
 this.currentFeatures = { ...this.defaultFeatures }; // Konfigurasi
        this.initialized = false;
        this.initPromise = null;
    }

    /**
 * Inisialisasi
     */
    async waitForInitialization() {
        if (!this.initPromise) {
            this.initPromise = this.init();
        }
        await this.initPromise;
        return this.initialized;
    }

    /**
 * InisialisasiKonfigurasi
     */
    async init() {
        try {
 // pub-configAmbilKonfigurasi
            const config = await this.getConfigFromPubConfig();
            if (config) {
 this.currentFeatures = { ...config }; // Simpan
                this.initialized = true;
                return;
            }
        } catch (error) {
 console.warn('pub-configGagal memuat konfigurasi:', error);
        }

 // pub-configGagal, DefaultKonfigurasi
 this.currentFeatures = { ...this.defaultFeatures }; // SimpanDefaultKonfigurasi
        this.initialized = true;
    }

    /**
 * PerbaruiconfigCache
     */
    updateConfigCache(config) {
        store.commit('setPubConfig', config);
        localStorage.setItem('pubConfig', JSON.stringify(config));
    }

    /**
 * pub-configAmbilKonfigurasi
     */
    async getConfigFromPubConfig() {
        return new Promise((resolve) => {
 // pub-configAmbilKonfigurasi
            Api.user.getPubConfig((result) => {
 // Hasil
                if (result && result.status === 200) {
 // data
                    if (result.data) {
                        const configCache = result.data.data || {};
 // code, code
                        if (result.data.code !== undefined) {
                            if (result.data.code === 0 && result.data.data && result.data.data.systemWebMenu) {
                                try {
                                    let config;
                                    if (typeof result.data.data.systemWebMenu === 'string') {
 // , UraiJSON
                                        config = JSON.parse(result.data.data.systemWebMenu);
                                    } else {
 // , 
                                        config = result.data.data.systemWebMenu;
                                    }

 // Konfigurasifeatures
                                    if (config && config.features) {
 // knowledgeBaseKonfigurasi
                                        if (!config.features.knowledgeBase) {
 console.warn('KonfigurasiknowledgeBase, DefaultKonfigurasi');
                                            config.features = { ...this.defaultFeatures, ...config.features };
                                        }
                                        resolve(config.features);
                                    } else {
 console.warn('Konfigurasifeatures, DefaultKonfigurasi');
                                        resolve(this.defaultFeatures);
                                    }
                                    configCache.systemWebMenu = config;
                                } catch (error) {
 console.warn('ProsessystemWebMenuKonfigurasiGagal:', error);
                                    resolve(null);
                                }
                            } else {
 console.warn('code0Data, DefaultKonfigurasi');
                                resolve(null);
                            }
                        } else {
 // code, systemWebMenu
                            if (result.data && result.data.systemWebMenu) {
                                try {
                                    let config;
                                    if (typeof result.data.systemWebMenu === 'string') {
 // , UraiJSON
                                        config = JSON.parse(result.data.systemWebMenu);
                                    } else {
 // , 
                                        config = result.data.systemWebMenu;
                                    }

 // Konfigurasifeatures
                                    if (config && config.features) {
 // knowledgeBaseKonfigurasi
                                        if (!config.features.knowledgeBase) {
 console.warn('KonfigurasiknowledgeBase, DefaultKonfigurasi');
                                            config.features = { ...this.defaultFeatures, ...config.features };
                                        }
                                        resolve(config.features);
                                    } else {
 console.warn('Konfigurasifeatures, DefaultKonfigurasi');
                                        resolve(this.defaultFeatures);
                                    }
                                    configCache.systemWebMenu = config;
                                } catch (error) {
 console.warn('ProsessystemWebMenuKonfigurasiGagal:', error);
                                    resolve(null);
                                }
                            } else {
 console.warn('systemWebMenuData, DefaultKonfigurasi');
                                resolve(null);
                            }
                        }
                        this.updateConfigCache(configCache)
                    } else {
 console.warn('Datadata, DefaultKonfigurasi');
                        resolve(null);
                    }
                } else {
 console.warn('pub-configGagal, DefaultKonfigurasi');
                    resolve(null);
                }
            });
        });
    }

    /**
 * AmbilKonfigurasi
     */
    getCurrentConfig() {
 // Konfigurasi
        return this.currentFeatures;
    }

    /**
 * SimpanKonfigurasiAPI
     */
    async saveConfig(config) {
        try {
 // PerbaruiKonfigurasi
            this.currentFeatures = { ...config };

 // SimpanAPI
            this.saveConfigToAPI(config).catch(error => {
 console.warn('SimpanKonfigurasiAPIGagal:', error);
            }).finally(() => {
                this.init()
            });

 // Konfigurasi
            window.dispatchEvent(new CustomEvent('featureConfigChanged', {
                detail: config
            }));
        } catch (error) {
 console.error('SimpanKonfigurasiGagal:', error);
        }
    }

    /**
 * SimpanKonfigurasiAPI
     */
    async saveConfigToAPI(config) {
        return new Promise((resolve) => {
 // ID(600)PerbaruiParameter
            Api.admin.updateParam(
                {
                    id: 600,
                    paramCode: 'system-web.menu',
                    paramValue: JSON.stringify({
                        features: config,
                        groups: {
                            featureManagement: ["voiceprintRecognition", "voiceClone", "knowledgeBase", "mcpAccessPoint", "addressBook"],
                            voiceManagement: ["vad", "asr"]
                        }
                    }),
                    valueType: 'json',
 remark: 'Konfigurasi'
                },
                (updateResult) => {
                    if (updateResult.code === 0) {
                        resolve();
                    } else {
 // PerbaruiGagal, Parametertidak ditemukanKesalahan, SimpanlocalStorage
 console.warn('PerbaruiParameterGagal:', updateResult.msg);
 resolve(); // SimpanlocalStorage
                    }
                },
                (error) => {
 console.warn('PerbaruiParameterGagal:', error);
 resolve(); // SimpanlocalStorage
                }
            );
        });
    }



    /**
 * AmbilKonfigurasi
     */
    getAllFeatures() {
        return this.getCurrentConfig();
    }

    /**
 * AmbilKonfigurasi()
     */
    getConfig() {
        const features = this.getAllFeatures();
        return {
            voiceprintRecognition: features.voiceprintRecognition?.enabled || false,
            voiceClone: features.voiceClone?.enabled || false,
            knowledgeBase: features.knowledgeBase?.enabled || false,
            mcpAccessPoint: features.mcpAccessPoint?.enabled || false,
            vad: features.vad?.enabled || false,
            asr: features.asr?.enabled || false,
            addressBook: features.addressBook?.enabled || false
        };
    }

    /**
 * AmbilStatus
     */
    getFeatureStatus(featureKey) {
        const features = this.getAllFeatures();
        return features[featureKey]?.enabled || false;
    }

    /**
 * Status
     */
    setFeatureStatus(featureKey, enabled) {
        const features = this.getAllFeatures();
        if (features[featureKey]) {
            features[featureKey].enabled = enabled;
            this.saveConfig(features);
            return true;
        }
        return false;
    }

    /**
 * Aktif
     */
    enableFeature(featureKey) {
        return this.setFeatureStatus(featureKey, true);
    }

    /**
 * Nonaktif
     */
    disableFeature(featureKey) {
        return this.setFeatureStatus(featureKey, false);
    }

    /**
 * Status
     */
    toggleFeature(featureKey) {
        const currentStatus = this.getFeatureStatus(featureKey);
        return this.setFeatureStatus(featureKey, !currentStatus);
    }

    /**
 * DefaultStatus
     */
    resetToDefault() {
        this.saveConfig(this.defaultFeatures);
    }

    /**
 * PerbaruiStatus
     */
    updateFeatures(featureUpdates) {
        const features = this.getAllFeatures();
        Object.keys(featureUpdates).forEach(featureKey => {
            if (features[featureKey]) {
                features[featureKey].enabled = featureUpdates[featureKey];
            } else if (this.defaultFeatures[featureKey]) {
                features[featureKey] = { ...this.defaultFeatures[featureKey] };
                features[featureKey].enabled = featureUpdates[featureKey];
            }
        });
        this.saveConfig(features);
    }

    /**
 * AmbilAktifDaftar
     */
    getEnabledFeatures() {
        const features = this.getAllFeatures();
        return Object.keys(features).filter(key => features[key].enabled);
    }

    /**
 * Aktif
     */
    isFeatureEnabled(featureKey) {
        return this.getFeatureStatus(featureKey);
    }
}

// Buat
const featureManager = new FeatureManager();

export default featureManager;