package xiaozhi.common.exception;

/**
 * Kesalahan, 5, 2, 3
 * <p>
 * : 10001(10, 001)
 * </p>
 * Copyright (c) All rights reserved.
 * Website: https://www.renren.io
 */
public interface ErrorCode {
    int INTERNAL_SERVER_ERROR = 500;
    int UNAUTHORIZED = 401;
    int FORBIDDEN = 403;

    int NOT_NULL = 10001;
    int DB_RECORD_EXISTS = 10002;
    int PARAMS_GET_ERROR = 10003;
    int ACCOUNT_PASSWORD_ERROR = 10004;
    int ACCOUNT_DISABLE = 10005;
    int IDENTIFIER_NOT_NULL = 10006;
    int CAPTCHA_ERROR = 10007;
    int PHONE_NOT_NULL = 10008;
    int PASSWORD_ERROR = 10009;

    int SUPERIOR_DEPT_ERROR = 10011;
    int SUPERIOR_MENU_ERROR = 10012;
    int DATA_SCOPE_PARAMS_ERROR = 10013;
    int DEPT_SUB_DELETE_ERROR = 10014;
    int DEPT_USER_DELETE_ERROR = 10015;

    int UPLOAD_FILE_EMPTY = 10019;
    int TOKEN_NOT_EMPTY = 10020;
    int TOKEN_INVALID = 10021;
    int ACCOUNT_LOCK = 10022;

    int OSS_UPLOAD_FILE_ERROR = 10024;

    int REDIS_ERROR = 10027;
    int JOB_ERROR = 10028;
    int INVALID_SYMBOL = 10029;
    int PASSWORD_LENGTH_ERROR = 10030;
    int PASSWORD_WEAK_ERROR = 10031;
    int DEL_MYSELF_ERROR = 10032;
    int DEVICE_CAPTCHA_ERROR = 10033;

 // ParameterValidasiKesalahan
    int PARAM_VALUE_NULL = 10034;
    int PARAM_TYPE_NULL = 10035;
    int PARAM_TYPE_INVALID = 10036;
    int PARAM_NUMBER_INVALID = 10037;
    int PARAM_BOOLEAN_INVALID = 10038;
    int PARAM_ARRAY_INVALID = 10039;
    int PARAM_JSON_INVALID = 10040;

    int OTA_DEVICE_NOT_FOUND = 10041;
    int OTA_DEVICE_NEED_BIND = 10042;

 // TambahKesalahan
    int DELETE_DATA_FAILED = 10043;
    int USER_NOT_LOGIN = 10044;
    int WEB_SOCKET_CONNECT_FAILED = 10045;
    int VOICE_PRINT_SAVE_ERROR = 10046;
    int TODAY_SMS_LIMIT_REACHED = 10047;
    int OLD_PASSWORD_ERROR = 10048;
    int INVALID_LLM_TYPE = 10049;
    int TOKEN_GENERATE_ERROR = 10050;
    int RESOURCE_NOT_FOUND = 10051;

 // TambahKesalahan
    int DEFAULT_AGENT_NOT_FOUND = 10052;
    int AGENT_NOT_FOUND = 10053;
    int VOICEPRINT_API_NOT_CONFIGURED = 10054;
    int SMS_SEND_FAILED = 10055;
    int SMS_CONNECTION_FAILED = 10056;
    int AGENT_VOICEPRINT_CREATE_FAILED = 10057;
    int AGENT_VOICEPRINT_UPDATE_FAILED = 10058;
    int AGENT_VOICEPRINT_DELETE_FAILED = 10059;
    int SMS_SEND_TOO_FREQUENTLY = 10060;
    int ACTIVATION_CODE_EMPTY = 10061;
    int ACTIVATION_CODE_ERROR = 10062;
    int DEVICE_ALREADY_ACTIVATED = 10063;
 // DefaultHapusKesalahan
    int DEFAULT_MODEL_DELETE_ERROR = 10064;
 // MasukKesalahan
 int ADD_DATA_FAILED = 10065; // TambahDataGagal
 int UPDATE_DATA_FAILED = 10066; // UbahDataGagal
 int SMS_CAPTCHA_ERROR = 10067; // CaptchaKesalahan
 int MOBILE_REGISTER_DISABLED = 10068; // AktifkanDaftar
 int USERNAME_NOT_PHONE = 10069; // Pengguna
 int PHONE_ALREADY_REGISTERED = 10070; // Daftar
 int PHONE_NOT_REGISTERED = 10071; // Daftar
 int USER_REGISTER_DISABLED = 10072; // PenggunaDaftar
 int RETRIEVE_PASSWORD_DISABLED = 10073; // AktifkanKata Sandi
 int PHONE_FORMAT_ERROR = 10074; // Format
 int SMS_CODE_ERROR = 10075; // CaptchaKesalahan

 // KamusTipeKesalahan
 int DICT_TYPE_NOT_EXIST = 10076; // KamusTipetidak ditemukan
 int DICT_TYPE_DUPLICATE = 10077; // KamusTipe

 // ProsesKesalahan
 int RESOURCE_READ_ERROR = 10078; // Gagal

 // Agen AIKesalahan
 int LLM_INTENT_PARAMS_MISMATCH = 10079; // LLMLLMIntent, Parameter

 // Kesalahan
 int VOICEPRINT_ALREADY_REGISTERED = 10080; // Daftar
 int VOICEPRINT_DELETE_ERROR = 10081; // HapusKesalahan
 int VOICEPRINT_UPDATE_NOT_ALLOWED = 10082; // Ubah, Daftar
 int VOICEPRINT_UPDATE_ADMIN_ERROR = 10083; // UbahKesalahan, Silakan 
 int VOICEPRINT_API_URI_ERROR = 10084; // AlamatKesalahan
 int VOICEPRINT_AUDIO_NOT_BELONG_AGENT = 10085; // AudioDataAgen AI
 int VOICEPRINT_AUDIO_EMPTY = 10086; // AudioData
 int VOICEPRINT_REGISTER_REQUEST_ERROR = 10087; // SimpanPermintaan gagal
 int VOICEPRINT_REGISTER_PROCESS_ERROR = 10088; // SimpanProsesGagal
 int VOICEPRINT_UNREGISTER_REQUEST_ERROR = 10089; // Permintaan gagal
 int VOICEPRINT_UNREGISTER_PROCESS_ERROR = 10090; // ProsesGagal
 int VOICEPRINT_IDENTIFY_REQUEST_ERROR = 10091; // Sidik Suara (Voiceprint)Permintaan gagal

 int LLM_NOT_EXIST = 10092; // LLMtidak ditemukan
 int MODEL_REFERENCED_BY_AGENT = 10093; // Konfigurasi ModelAgen AI, Hapus
 int LLM_REFERENCED_BY_INTENT = 10094; // LLMKonfigurasi, Hapus

 // Kesalahan
 int INVALID_SERVER_ACTION = 10095; // tidak valid
 int SERVER_WEBSOCKET_NOT_CONFIGURED = 10096; // belum dikonfigurasiWebSocketAlamat
 int TARGET_WEBSOCKET_NOT_EXIST = 10097; // WebSocketAlamattidak ditemukan

 // ParameterVerifikasiKesalahan
 int WEBSOCKET_URLS_EMPTY = 10098; // WebSocketAlamatDaftartidak boleh kosong
 int WEBSOCKET_URL_LOCALHOST = 10099; // WebSocketAlamatlocalhost127.0.0.1
 int WEBSOCKET_URL_FORMAT_ERROR = 10100; // WebSocketAlamatFormat
 int WEBSOCKET_CONNECTION_FAILED = 10101; // WebSocketKoneksiGagal
 int OTA_URL_EMPTY = 10102; // OTAAlamattidak boleh kosong
 int OTA_URL_LOCALHOST = 10103; // OTAAlamatlocalhost127.0.0.1
 int OTA_URL_PROTOCOL_ERROR = 10104; // OTAAlamathttphttps
 int OTA_URL_FORMAT_ERROR = 10105; // OTAAlamat/ota/
 int OTA_INTERFACE_ACCESS_FAILED = 10106; // OTAGagal
 int OTA_INTERFACE_FORMAT_ERROR = 10107; // OTAFormat
 int OTA_INTERFACE_VALIDATION_FAILED = 10108; // OTAVerifikasiGagal
 int MCP_URL_EMPTY = 10109; // MCPAlamattidak boleh kosong
 int MCP_URL_LOCALHOST = 10110; // MCPAlamatlocalhost127.0.0.1
 int MCP_URL_INVALID = 10111; // MCPAlamat
 int MCP_INTERFACE_ACCESS_FAILED = 10112; // MCPGagal
 int MCP_INTERFACE_FORMAT_ERROR = 10113; // MCPFormat
 int MCP_INTERFACE_VALIDATION_FAILED = 10114; // MCPVerifikasiGagal
 int VOICEPRINT_URL_EMPTY = 10115; // Alamattidak boleh kosong
 int VOICEPRINT_URL_LOCALHOST = 10116; // Alamatlocalhost127.0.0.1
 int VOICEPRINT_URL_INVALID = 10117; // Alamat
 int VOICEPRINT_URL_PROTOCOL_ERROR = 10118; // Alamathttphttps
 int VOICEPRINT_INTERFACE_ACCESS_FAILED = 10119; // Gagal
 int VOICEPRINT_INTERFACE_FORMAT_ERROR = 10120; // Format
 int VOICEPRINT_INTERFACE_VALIDATION_FAILED = 10121; // VerifikasiGagal
 int MQTT_SECRET_EMPTY = 10122; // mqttKunci APItidak boleh kosong
 int MQTT_SECRET_LENGTH_INSECURE = 10123; // mqttKunci API
 int MQTT_SECRET_CHARACTER_INSECURE = 10124; // mqttKunci API
 int MQTT_SECRET_WEAK_PASSWORD = 10125; // mqttKunci APIKata Sandi
 int DICT_LABEL_DUPLICATE = 10128; // Kamus
 int SM2_KEY_NOT_CONFIGURED = 10129; // SM2Kunci APIbelum dikonfigurasi
 int SM2_DECRYPT_ERROR = 10130; // SM2Gagal
 int MODEL_TYPE_PROVIDE_CODE_NOT_NULL = 10131; // modelTypeprovideCodetidak boleh kosong

 // Kesalahan
 int CHAT_HISTORY_NO_PERMISSION = 10132; // IzinAgen AI
 int CHAT_HISTORY_SESSION_ID_NOT_NULL = 10133; // IDtidak boleh kosong
 int CHAT_HISTORY_AGENT_ID_NOT_NULL = 10134; // Agen AIIDtidak boleh kosong
 int CHAT_HISTORY_DOWNLOAD_FAILED = 10135; // UnduhGagal
 int DOWNLOAD_LINK_EXPIRED = 10136; // Unduhtidak valid
 int DOWNLOAD_LINK_INVALID = 10137; // Unduhtidak valid
 int CHAT_ROLE_USER = 10138; // PenggunaPeran
 int CHAT_ROLE_AGENT = 10139; // Agen AIPeran

 // Kesalahan
 int VOICE_CLONE_AUDIO_EMPTY = 10140; // AudioBerkastidak boleh kosong
 int VOICE_CLONE_NOT_AUDIO_FILE = 10141; // AudioBerkas
 int VOICE_CLONE_AUDIO_TOO_LARGE = 10142; // AudioBerkas10MB
 int VOICE_CLONE_UPLOAD_FAILED = 10143; // UnggahGagal
 int VOICE_CLONE_RECORD_NOT_EXIST = 10144; // tidak ditemukan
 int VOICE_RESOURCE_INFO_EMPTY = 10145; // Suaratidak boleh kosong
 int VOICE_RESOURCE_PLATFORM_NAME_EMPTY = 10146; // Namatidak boleh kosong
 int VOICE_RESOURCE_ID_EMPTY = 10147; // SuaraIDtidak boleh kosong
 int VOICE_RESOURCE_ACCOUNT_EMPTY = 10148; // tidak boleh kosong
 int VOICE_RESOURCE_DELETE_ID_EMPTY = 10149; // HapusSuaraIDtidak boleh kosong
 int VOICE_RESOURCE_NO_PERMISSION = 10150; // Izin
 int VOICE_CLONE_AUDIO_NOT_UPLOADED = 10151; // Silakan UnggahAudioBerkas
 int VOICE_CLONE_MODEL_CONFIG_NOT_FOUND = 10152; // Konfigurasi Model
 int VOICE_CLONE_MODEL_TYPE_NOT_FOUND = 10153; // Tipe
 int VOICE_CLONE_TRAINING_FAILED = 10154; // Gagal
 int VOICE_CLONE_HUOSHAN_CONFIG_MISSING = 10155; // Konfigurasi
 int VOICE_CLONE_RESPONSE_FORMAT_ERROR = 10156; // ResponsFormatKesalahan
 int VOICE_CLONE_REQUEST_FAILED = 10157; // Permintaan gagal
 int VOICE_CLONE_PREFIX = 10158; // Suara
 int VOICE_ID_ALREADY_EXISTS = 10159; // SuaraID
 int VOICE_CLONE_HUOSHAN_VOICE_ID_ERROR = 10160; // SuaraIDFormatKesalahan

 // PerangkatKesalahan
 int MAC_ADDRESS_ALREADY_EXISTS = 10161; // MacAlamat
 // Kesalahan
 int MODEL_PROVIDER_NOT_EXIST = 10162; // Penyediatidak ditemukan

 // Basis PengetahuanKesalahan
 int Knowledge_Base_RECORD_NOT_EXISTS = 10163; // Basis Pengetahuantidak ditemukan
 int RAG_CONFIG_NOT_FOUND = 10164; // RAGKonfigurasi
 int RAG_CONFIG_TYPE_ERROR = 10165; // RAGKonfigurasiTipeKesalahan
 int RAG_DEFAULT_CONFIG_NOT_FOUND = 10166; // DefaultRAGKonfigurasi
 int RAG_API_ERROR = 10167; // RAGGagal
 int UPLOAD_FILE_ERROR = 10168; // UnggahBerkasGagal
 int NO_PERMISSION = 10169; // Izin
 int KNOWLEDGE_BASE_NAME_EXISTS = 10170; // Basis Pengetahuan
 int RAG_API_ERROR_URL_NULL = 10171; // RAGKonfigurasibase_url, Silakan Konfigurasi
 int RAG_API_ERROR_API_KEY_NULL = 10172; // RAGKonfigurasiapi_key, Silakan Konfigurasi
 int RAG_API_ERROR_API_KEY_INVALID = 10173; // RAGKonfigurasiapi_key, Silakan APIKunci API
 int RAG_API_ERROR_URL_INVALID = 10174; // RAGKonfigurasibase_urlFormat, Silakan 
 int RAG_DATASET_ID_NOT_NULL = 10176; // RAGKonfigurasidataset_idtidak boleh kosong
 int RAG_MODEL_ID_NOT_NULL = 10177; // RAGKonfigurasimodel_idtidak boleh kosong
 int RAG_DATASET_ID_AND_MODEL_ID_NOT_NULL = 10178; // RAGKonfigurasidataset_idmodel_idtidak boleh kosong
 int RAG_FILE_NAME_NOT_NULL = 10179; // BerkasNamatidak boleh kosong
 int RAG_FILE_CONTENT_EMPTY = 10180; // Berkastidak boleh kosong

 // PerangkatKesalahan()
 int MCA_NOT_NULL = 10175; // macAlamattidak boleh kosong

 // Kloning Suara()
 int VOICE_CLONE_NAME_NOT_NULL = 10181; // Kloning SuaraNamatidak boleh kosong
 int VOICE_CLONE_AUDIO_NOT_FOUND = 10182; // Kloning SuaraAudiotidak ditemukan

 // Agen AITemplateKesalahan()
 int AGENT_TEMPLATE_NOT_FOUND = 10183; // DefaultAgen AI

 // Basis PengetahuanKesalahan
 int RAG_ADAPTER_TYPE_NOT_SUPPORTED = 10184; // tidak didukungTipe
 int RAG_CONFIG_VALIDATION_FAILED = 10185; // RAGKonfigurasiVerifikasiGagal
 int RAG_ADAPTER_CREATION_FAILED = 10186; // BuatGagal
 int RAG_ADAPTER_INIT_FAILED = 10187; // Gagal diinisialisasi
 int RAG_ADAPTER_CONNECTION_FAILED = 10188; // KoneksiGagal
 int RAG_ADAPTER_OPERATION_FAILED = 10189; // Gagal
 int RAG_ADAPTER_NOT_FOUND = 10190; // 
 int RAG_ADAPTER_CACHE_ERROR = 10191; // CacheKesalahan
 int RAG_ADAPTER_TYPE_NOT_FOUND = 10192; // Tipe

 // PerangkatKesalahan
 int DEVICE_ID_NOT_NULL = 10193; // PerangkatIDtidak boleh kosong
 int DEVICE_NOT_EXIST = 10194; // Perangkattidak ditemukan
 int OTA_UPLOAD_COUNT_EXCEED = 10195; // OTAUnggah

 // Agen AIKesalahan
 int AGENT_TAG_NAME_DUPLICATE = 10196; // Nama
 int AGENT_TAG_NAME_EMPTY = 10197; // Namatidak boleh kosong
 int AGENT_TAG_NOT_EXIST = 10198; // tidak ditemukan

 int RAG_DOCUMENT_PARSING_DELETE_ERROR = 10199; // DokumenUrai, Hapus

 // Agen AIMCPKesalahan
 int MCP_ACCESS_POINT_ADDRESS_NO_PERMISSION = 10200; // IzinAgen AIMCPAlamat
 int MCP_ACCESS_POINT_ADDRESS_NOT_CONFIGURED = 10201; // Silakan ParameterKonfigurasimcpAlamat
 int MCP_ACCESS_POINT_TOOLS_LIST_NO_PERMISSION = 10202; // IzinAgen AIMCPDaftar

 // Kesalahan
 int CORRECT_WORD_FILE_NAME_EXISTS = 10203; // Berkas
 int FILE_SIZE_OVER_LIMIT = 10204; // Berkas
 int PARAM_VALIDATE_FAILED = 10205; // ParameterValidasiGagal(, Dokumen)
}
