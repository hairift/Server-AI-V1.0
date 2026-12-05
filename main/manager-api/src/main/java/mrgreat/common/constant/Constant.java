package mrgreat.common.constant;

import lombok.Getter;

/**
 * 
 * Copyright (c) All rights reserved.
 * Website: https://www.renren.io
 */
public interface Constant {
    /**
 * Berhasil
     */
    int SUCCESS = 1;
    /**
 * Gagal
     */
    int FAIL = 0;
    /**
     * OK
     */
    String OK = "OK";
    /**
 * Pengguna
     */
    String USER_KEY = "userId";
    /**
 * 
     */
    Long MENU_ROOT = 0L;
    /**
 * 
     */
    Long DEPT_ROOT = 0L;
    /**
 * DataKamus
     */
    Long DICT_ROOT = 0L;
    /**
 * 
     */
    String ASC = "asc";
    /**
 * 
     */
    String DESC = "desc";
    /**
 * BuatWaktu
     */
    String CREATE_DATE = "create_date";

    /**
 * BuatWaktu
     */
    String ID = "id";

    /**
 * DataIzin
     */
    String SQL_FILTER = "sqlFilter";

    /**
 * 
     */
    String PAGE = "page";
    /**
 * 
     */
    String LIMIT = "limit";
    /**
 * 
     */
    String ORDER_FIELD = "orderField";
    /**
 * 
     */
    String ORDER = "order";

    /**
 * Permintaan
     */
    String AUTHORIZATION = "Authorization";

    /**
 * ServerKunci API
     */
    String SERVER_SECRET = "server.secret";

    /**
 * SM2
     */
    String SM2_PUBLIC_KEY = "server.public_key";

    /**
 * SM2
     */
    String SM2_PRIVATE_KEY = "server.private_key";

    /**
 * websocketAlamat
     */
    String SERVER_WEBSOCKET = "server.websocket";

    /**
 * mqtt gateway Konfigurasi
     */
    String SERVER_MQTT_GATEWAY = "server.mqtt_gateway";

    /**
 * otaAlamat
     */
    String SERVER_OTA = "server.ota";

    /**
 * PenggunaDaftar
     */
    String SERVER_ALLOW_USER_REGISTER = "server.allow_user_register";

    /**
 * CaptchaAlamat
     */
    String SERVER_FRONTED_URL = "server.fronted_url";

    /**
 * Path
     */
    String FILE_EXTENSION_SEG = ".";

    /**
 * mcpPath
     */
    String SERVER_MCP_ENDPOINT = "server.mcp_endpoint";

    /**
 * mcpPath
     */
    String SERVER_VOICE_PRINT = "server.voice_print";

    /**
 * mqttKunci API
     */
    String SERVER_MQTT_SECRET = "server.mqtt_signature_key";

    /**
 * WebSocketAutentikasi
     */
    String SERVER_AUTH_ENABLED = "server.auth.enabled";

    /**
 * Konfigurasi
     */
    String SYSTEM_WEB_MENU = "system-web.menu";

    /**
 * 
     */
    String MEMORY_NO_MEM = "Memory_nomem";

    /**
 * ()
     */
    String MEMORY_MEM_REPORT_ONLY = "Memory_mem_report_only";

    /**
 * Mem0AI
     */
    String MEMORY_MEM0AI = "Memory_mem0ai";

    /**
 * PowerMem
     */
    String MEMORY_POWERMEM = "Memory_powermem";

    /**
 * 
     */
    String VOICE_CLONE_HUOSHAN_DOUBLE_STREAM = "huoshan_double_stream";

    /**
 * RAGKonfigurasiTipe
     */
    String RAG_CONFIG_TYPE = "RAG";

    enum SysBaseParam {
        /**
 * ICP
         */
        BEIAN_ICP_NUM("server.beian_icp_num"),
        /**
 * GA
         */
        BEIAN_GA_NUM("server.beian_ga_num"),
        /**
 * Nama
         */
        SERVER_NAME("server.name");

        private String value;

        SysBaseParam(String value) {
            this.value = value;
        }

        public String getValue() {
            return value;
        }
    }

    /**
 * Status
     */
    enum TrainStatus {
        /**
 * 
         */
        NOT_TRAINED(0),
        /**
 * 
         */
        TRAINING(1),
        /**
 * 
         */
        TRAINED(2),
        /**
 * Gagal
         */
        TRAIN_FAILED(3);

        private final int code;

        TrainStatus(int code) {
            this.code = code;
        }

        public int getCode() {
            return code;
        }
    }

    /**
 * 
     */
    enum SysMSMParam {
        /**
 * keyID
         */
        ALIYUN_SMS_ACCESS_KEY_ID("aliyun.sms.access_key_id"),
        /**
 * Kunci API
         */
        ALIYUN_SMS_ACCESS_KEY_SECRET("aliyun.sms.access_key_secret"),
        /**
 * 
         */
        ALIYUN_SMS_SIGN_NAME("aliyun.sms.sign_name"),
        /**
 * Template
         */
        ALIYUN_SMS_SMS_CODE_TEMPLATE_CODE("aliyun.sms.sms_code_template_code"),
        /**
 * Kirim
         */
        SERVER_SMS_MAX_SEND_COUNT("server.sms_max_send_count"),
        /**
 * AktifkanDaftar
         */
        SERVER_ENABLE_MOBILE_REGISTER("server.enable_mobile_register");

        private String value;

        SysMSMParam(String value) {
            this.value = value;
        }

        public String getValue() {
            return value;
        }
    }

    /**
 * DataStatus
     */
    enum DataOperation {
        /**
 * 
         */
        INSERT("I"),
        /**
 * Ubah
         */
        UPDATE("U"),
        /**
 * Hapus
         */
        DELETE("D");

        private String value;

        DataOperation(String value) {
            this.value = value;
        }

        public String getValue() {
            return value;
        }
    }

    @Getter
    enum ChatHistoryConfEnum {
 IGNORE(0, ""),
 RECORD_TEXT(1, "Teks"),
 RECORD_TEXT_AUDIO(2, "TeksAudio");

        private final int code;
        private final String name;

        ChatHistoryConfEnum(int code, String name) {
            this.code = code;
            this.name = name;
        }
    }

    /**
 * 
     */
    public static final String VERSION = "0.9.8";

    /**
 * tidak validURL
     */
    String INVALID_FIRMWARE_URL = "http://mrgreat.server.com:8002/mrgreat/otaMag/download/NOT_ACTIVATED_FIRMWARE_THIS_IS_A_INVALID_URL";

    /**
 * KamusTipe
     */
    enum DictType {
        /**
 * 
         */
        MOBILE_AREA("MOBILE_AREA");

        private String value;

        DictType(String value) {
            this.value = value;
        }

        public String getValue() {
            return value;
        }
    }
}