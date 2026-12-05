-- liquibase formatted sql

-- changeset tykechen:202607071530
CREATE TABLE IF NOT EXISTS `ai_agent_snapshot` (
 `id` VARCHAR(32) NOT NULL COMMENT 'ID',
 `agent_id` VARCHAR(32) NOT NULL COMMENT 'Agen AIID',
 `user_id` BIGINT DEFAULT NULL COMMENT 'PenggunaID',
 `version_no` INT UNSIGNED NOT NULL COMMENT '',
 `snapshot_data` JSON NOT NULL DEFAULT (JSON_OBJECT()) COMMENT 'Data',
 `changed_fields` JSON DEFAULT NULL COMMENT '',
 `source` VARCHAR(32) DEFAULT 'config' COMMENT '',
 `restore_from_snapshot_id` VARCHAR(32) DEFAULT NULL COMMENT 'ID',
 `restore_from_version_no` INT UNSIGNED DEFAULT NULL COMMENT '',
 `creator` BIGINT DEFAULT NULL COMMENT 'Buat',
 `created_at` DATETIME DEFAULT CURRENT_TIMESTAMP COMMENT 'BuatWaktu',
    PRIMARY KEY (`id`),
    UNIQUE KEY `uk_agent_version` (`agent_id`, `version_no`),
    INDEX `idx_agent_created_at` (`agent_id`, `created_at`),
    INDEX `idx_snapshot_user_created_at` (`user_id`, `created_at`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='Agen AIKonfigurasi';
