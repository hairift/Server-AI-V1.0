-- Penyedia
DROP TABLE IF EXISTS `ai_model_provider`;
CREATE TABLE `ai_model_provider` (
 `id` VARCHAR(32) NOT NULL COMMENT '',
 `model_type` VARCHAR(20) COMMENT 'Tipe(Memory/ASR/VAD/LLM/TTS)',
 `provider_code` VARCHAR(50) COMMENT 'PenyediaTipe',
 `name` VARCHAR(50) COMMENT 'PenyediaNama',
 `fields` JSON COMMENT 'PenyediaDaftar(JSONFormat)',
 `sort` INT UNSIGNED DEFAULT 0 COMMENT '',
 `creator` BIGINT COMMENT 'Buat',
 `create_date` DATETIME COMMENT 'BuatWaktu',
 `updater` BIGINT COMMENT 'Perbarui',
 `update_date` DATETIME COMMENT 'PerbaruiWaktu',
    PRIMARY KEY (`id`),
 INDEX `idx_ai_model_provider_model_type` (`model_type`) COMMENT 'BuatTipe, TipePenyedia'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='Konfigurasi Model';

-- Konfigurasi Model
DROP TABLE IF EXISTS `ai_model_config`;
CREATE TABLE `ai_model_config` (
 `id` VARCHAR(32) NOT NULL COMMENT '',
 `model_type` VARCHAR(20) COMMENT 'Tipe(Memory/ASR/VAD/LLM/TTS)',
 `model_code` VARCHAR(50) COMMENT '(AliLLM, DoubaoTTS)',
 `model_name` VARCHAR(50) COMMENT 'Nama',
 `is_default` TINYINT(1) DEFAULT 0 COMMENT 'DefaultKonfigurasi(0 1)',
 `is_enabled` TINYINT(1) DEFAULT 0 COMMENT 'Aktif',
 `config_json` JSON COMMENT 'Konfigurasi Model(JSONFormat)',
 `doc_link` VARCHAR(200) COMMENT 'Dokumen',
 `remark` VARCHAR(255) COMMENT 'Catatan',
 `sort` INT UNSIGNED DEFAULT 0 COMMENT '',
 `creator` BIGINT COMMENT 'Buat',
 `create_date` DATETIME COMMENT 'BuatWaktu',
 `updater` BIGINT COMMENT 'Perbarui',
 `update_date` DATETIME COMMENT 'PerbaruiWaktu',
    PRIMARY KEY (`id`),
 INDEX `idx_ai_model_config_model_type` (`model_type`) COMMENT 'BuatTipe, TipeKonfigurasi'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='Konfigurasi Model';

-- TTS Suara
DROP TABLE IF EXISTS `ai_tts_voice`;
CREATE TABLE `ai_tts_voice` (
 `id` VARCHAR(32) NOT NULL COMMENT '',
 `tts_model_id` VARCHAR(32) COMMENT ' TTS ',
 `name` VARCHAR(20) COMMENT 'SuaraNama',
 `tts_voice` VARCHAR(50) COMMENT 'Suara',
 `languages` VARCHAR(50) COMMENT 'Bahasa',
 `voice_demo` VARCHAR(500) DEFAULT NULL COMMENT 'Suara Demo',
 `remark` VARCHAR(255) COMMENT 'Catatan',
 `sort` INT UNSIGNED DEFAULT 0 COMMENT '',
 `creator` BIGINT COMMENT 'Buat',
 `create_date` DATETIME COMMENT 'BuatWaktu',
 `updater` BIGINT COMMENT 'Perbarui',
 `update_date` DATETIME COMMENT 'PerbaruiWaktu',
    PRIMARY KEY (`id`),
 INDEX `idx_ai_tts_voice_tts_model_id` (`tts_model_id`) COMMENT 'Buat TTS , Suara'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='TTS Suara';

-- Agen AIKonfigurasiTemplate
DROP TABLE IF EXISTS `ai_agent_template`;
CREATE TABLE `ai_agent_template` (
 `id` VARCHAR(32) NOT NULL COMMENT 'Agen AI',
 `agent_code` VARCHAR(36) COMMENT 'Agen AI',
 `agent_name` VARCHAR(64) COMMENT 'Agen AINama',
 `asr_model_id` VARCHAR(32) COMMENT 'Pengenalan Suara (ASR)',
 `vad_model_id` VARCHAR(64) COMMENT 'Deteksi Suara (VAD)',
 `llm_model_id` VARCHAR(32) COMMENT 'Model Bahasa (LLM)',
 `tts_model_id` VARCHAR(32) COMMENT 'Sintesis Suara (TTS)',
 `tts_voice_id` VARCHAR(32) COMMENT 'Suara',
 `mem_model_id` VARCHAR(32) COMMENT '',
 `intent_model_id` VARCHAR(32) COMMENT '',
 `system_prompt` TEXT COMMENT 'PeranParameter',
 `lang_code` VARCHAR(10) COMMENT 'Bahasa',
 `language` VARCHAR(10) COMMENT '',
 `sort` INT UNSIGNED DEFAULT 0 COMMENT '',
 `creator` BIGINT COMMENT 'Buat ID',
 `created_at` DATETIME COMMENT 'BuatWaktu',
 `updater` BIGINT COMMENT 'Perbarui ID',
 `updated_at` DATETIME COMMENT 'PerbaruiWaktu',
    PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='Agen AIKonfigurasiTemplate';

-- Agen AIKonfigurasi
DROP TABLE IF EXISTS `ai_agent`;
CREATE TABLE `ai_agent` (
 `id` VARCHAR(32) NOT NULL COMMENT 'Agen AI',
 `user_id` BIGINT COMMENT 'Pengguna ID',
 `agent_code` VARCHAR(36) COMMENT 'Agen AI',
 `agent_name` VARCHAR(64) COMMENT 'Agen AINama',
 `asr_model_id` VARCHAR(32) COMMENT 'Pengenalan Suara (ASR)',
 `vad_model_id` VARCHAR(64) COMMENT 'Deteksi Suara (VAD)',
 `llm_model_id` VARCHAR(32) COMMENT 'Model Bahasa (LLM)',
 `tts_model_id` VARCHAR(32) COMMENT 'Sintesis Suara (TTS)',
 `tts_voice_id` VARCHAR(32) COMMENT 'Suara',
 `mem_model_id` VARCHAR(32) COMMENT '',
 `intent_model_id` VARCHAR(32) COMMENT '',
 `system_prompt` TEXT COMMENT 'PeranParameter',
 `lang_code` VARCHAR(10) COMMENT 'Bahasa',
 `language` VARCHAR(10) COMMENT '',
 `sort` INT UNSIGNED DEFAULT 0 COMMENT '',
 `creator` BIGINT COMMENT 'Buat ID',
 `created_at` DATETIME COMMENT 'BuatWaktu',
 `updater` BIGINT COMMENT 'Perbarui ID',
 `updated_at` DATETIME COMMENT 'PerbaruiWaktu',
    PRIMARY KEY (`id`),
 INDEX `idx_ai_agent_user_id` (`user_id`) COMMENT 'BuatPengguna, PenggunaAgen AI'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='Agen AIKonfigurasi';

-- Perangkat
DROP TABLE IF EXISTS `ai_device`;
CREATE TABLE `ai_device` (
 `id` VARCHAR(32) NOT NULL COMMENT 'Perangkat',
 `user_id` BIGINT COMMENT 'Pengguna ID',
 `mac_address` VARCHAR(50) COMMENT 'MAC Alamat',
 `last_connected_at` DATETIME COMMENT 'KoneksiWaktu',
 `auto_update` TINYINT UNSIGNED DEFAULT 0 COMMENT 'Perbarui(0 Tutup/1 Aktifkan)',
 `board` VARCHAR(50) COMMENT 'Perangkat',
 `alias` VARCHAR(64) DEFAULT NULL COMMENT 'Perangkat',
 `agent_id` VARCHAR(32) COMMENT 'Agen AI ID',
 `app_version` VARCHAR(20) COMMENT '',
 `sort` INT UNSIGNED DEFAULT 0 COMMENT '',
 `creator` BIGINT COMMENT 'Buat',
 `create_date` DATETIME COMMENT 'BuatWaktu',
 `updater` BIGINT COMMENT 'Perbarui',
 `update_date` DATETIME COMMENT 'PerbaruiWaktu',
    PRIMARY KEY (`id`),
 INDEX `idx_ai_device_created_at` (`mac_address`) COMMENT 'Buatmac, Perangkat'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='Perangkat';

-- Sidik Suara (Voiceprint)
DROP TABLE IF EXISTS `ai_voiceprint`;
CREATE TABLE `ai_voiceprint` (
 `id` VARCHAR(32) NOT NULL COMMENT '',
 `name` VARCHAR(64) COMMENT 'Nama',
 `user_id` BIGINT COMMENT 'Pengguna ID(Pengguna)',
 `agent_id` VARCHAR(32) COMMENT 'Agen AI ID',
 `agent_code` VARCHAR(36) COMMENT 'Agen AI',
 `agent_name` VARCHAR(36) COMMENT 'Agen AINama',
 `description` VARCHAR(255) COMMENT 'Deskripsi',
 `embedding` LONGTEXT COMMENT '(JSON Format)',
 `memory` TEXT COMMENT 'Data',
 `sort` INT UNSIGNED DEFAULT 0 COMMENT '',
 `creator` BIGINT COMMENT 'Buat ID',
 `created_at` DATETIME COMMENT 'BuatWaktu',
 `updater` BIGINT COMMENT 'Perbarui ID',
 `updated_at` DATETIME COMMENT 'PerbaruiWaktu',
    PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='Sidik Suara (Voiceprint)';

-- 
DROP TABLE IF EXISTS `ai_chat_history`;
CREATE TABLE `ai_chat_history` (
 `id` VARCHAR(32) NOT NULL COMMENT '',
 `user_id` BIGINT COMMENT 'Pengguna',
 `agent_id` VARCHAR(32) DEFAULT NULL COMMENT 'Peran',
 `device_id` VARCHAR(32) DEFAULT NULL COMMENT 'Perangkat',
 `message_count` INT COMMENT '',
 `creator` BIGINT COMMENT 'Buat',
 `create_date` DATETIME COMMENT 'BuatWaktu',
 `updater` BIGINT COMMENT 'Perbarui',
 `update_date` DATETIME COMMENT 'PerbaruiWaktu',
    PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='';

-- 
DROP TABLE IF EXISTS `ai_chat_message`;
CREATE TABLE `ai_chat_message` (
 `id` VARCHAR(32) NOT NULL COMMENT '',
 `user_id` BIGINT COMMENT 'Pengguna',
 `chat_id` VARCHAR(64) COMMENT ' ID',
 `role` ENUM('user', 'assistant') COMMENT 'Peran(Pengguna)',
 `content` TEXT COMMENT '',
 `prompt_tokens` INT UNSIGNED DEFAULT 0 COMMENT 'Token',
 `total_tokens` INT UNSIGNED DEFAULT 0 COMMENT 'Token',
 `completion_tokens` INT UNSIGNED DEFAULT 0 COMMENT 'Token',
 `prompt_ms` INT UNSIGNED DEFAULT 0 COMMENT 'Durasi()',
 `total_ms` INT UNSIGNED DEFAULT 0 COMMENT 'Durasi()',
 `completion_ms` INT UNSIGNED DEFAULT 0 COMMENT 'Durasi()',
 `creator` BIGINT COMMENT 'Buat',
 `create_date` DATETIME COMMENT 'BuatWaktu',
 `updater` BIGINT COMMENT 'Perbarui',
 `update_date` DATETIME COMMENT 'PerbaruiWaktu',
    PRIMARY KEY (`id`),
 INDEX `idx_ai_chat_message_user_id_chat_id_role` (`user_id`, `chat_id`) COMMENT 'Pengguna ID, ID Peran, ',
 INDEX `idx_ai_chat_message_created_at` (`create_date`) COMMENT 'BuatWaktu, Waktu'
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='';
