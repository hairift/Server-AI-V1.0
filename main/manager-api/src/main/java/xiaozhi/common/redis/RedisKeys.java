package xiaozhi.common.redis;

/**
 * Redis Key 
 * Copyright (c) All rights reserved.
 * Website: https://www.renren.io
 */
public class RedisKeys {
    /**
 * ParameterKey
     */
    public static String getSysParamsKey() {
        return "sys:params";
    }

    /**
 * CaptchaKey
     */
    public static String getCaptchaKey(String uuid) {
        return "sys:captcha:" + uuid;
    }

    /**
 * DaftarPerangkatCaptchaKey
     */
    public static String getDeviceCaptchaKey(String captcha) {
        return "sys:device:captcha:" + captcha;
    }

    /**
 * PenggunaidKey
     */
    public static String getUserIdKey(Long userid) {
        return "sys:username:id:" + userid;
    }

    /**
 * NamaKey
     */
    public static String getModelNameById(String id) {
        return "model:name:" + id;
    }

    /**
 * Konfigurasi ModelKey
     */
    public static String getModelConfigById(String id) {
        return "model:data:" + id;
    }

    /**
 * AmbilSuaraNamaCachekey
     */
    public static String getTimbreNameById(String id) {
        return "timbre:name:" + id;
    }

    /**
 * AmbilPerangkatCachekey
     */
    public static String getAgentDeviceCountById(String id) {
        return "agent:device:count:" + id;
    }

    /**
 * AmbilAgen AIKoneksiWaktuCachekey
     */
    public static String getAgentDeviceLastConnectedAtById(String id) {
        return "agent:device:lastConnected:" + id;
    }

    /**
 * AmbilKonfigurasiCachekey
     */
    public static String getServerConfigKey() {
        return "server:config";
    }

    /**
 * AmbilSuaraDetailCachekey
     */
    public static String getTimbreDetailsKey(String id) {
        return "timbre:details:" + id;
    }

    /**
 * AmbilKey
     */
    public static String getVersionKey() {
        return "sys:version";
    }

    /**
 * OTAIDKey
     */
    public static String getOtaIdKey(String uuid) {
        return "ota:id:" + uuid;
    }

    /**
 * OTAUnduhKey
     */
    public static String getOtaDownloadCountKey(String uuid) {
        return "ota:download:count:" + uuid;
    }

    /**
 * AmbilKamusDataCachekey
     */
    public static String getDictDataByTypeKey(String dictType) {
        return "sys:dict:data:" + dictType;
    }

    /**
 * AmbilAgen AIAudioIDCachekey
     */
    public static String getAgentAudioIdKey(String uuid) {
        return "agent:audio:id:" + uuid;
    }

    /**
 * AmbilCaptchaCachekey
     */
    public static String getSMSValidateCodeKey(String phone) {
        return "sms:Validate:Code:" + phone;
    }

    /**
 * AmbilCaptchaKirimWaktuCachekey
     */
    public static String getSMSLastSendTimeKey(String phone) {
        return "sms:Validate:Code:" + phone + ":last_send_time";
    }

    /**
 * AmbilCaptchaKirimCachekey
     */
    public static String getSMSTodayCountKey(String phone) {
        return "sms:Validate:Code:" + phone + ":today_count";
    }

    /**
 * UUIDKey
     */
    public static String getChatHistoryKey(String uuid) {
        return "agent:chat:history:" + uuid;
    }

    /**
 * AmbilKloning SuaraAudioIDCachekey
     */
    public static String getVoiceCloneAudioIdKey(String uuid) {
        return "voiceClone:audio:id:" + uuid;
    }

    /**
 * AmbilBasis PengetahuanCachekey
     */
    public static String getKnowledgeBaseCacheKey(String datasetId) {
        return "knowledge:base:" + datasetId;
    }

    /**
 * AmbilDaftarPerangkatkey
     */
    public static String getTmpRegisterMacKey(String deviceId) {
        return "tmp_register_mac:" + deviceId;
    }

    /**
 * OTAPerangkat
     */
    public static String getOtaActivationCode(String activationCode) {
        return "ota:activation:code:" + activationCode;
    }

    /**
 * OTAAmbilPerangkatmac
     */
    public static String getOtaDeviceActivationInfo(String deviceId) {
        return "ota:activation:data:" + deviceId;
    }

    /**
 * OTAUnggah
     */
    public static String getOtaUploadCountKey(Long username) {
        return "ota:upload:count:" + username;
    }

    /**
 * PerangkatCacheKey
     */
    public static String getAddressBookKey() {
        return "device:address_book:all";
    }

}
