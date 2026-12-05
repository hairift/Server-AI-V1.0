-- liquibase formatted sql

-- changeset mrgreat:202512041515
CREATE TABLE ai_agent_context_provider (
 id VARCHAR(32) NOT NULL COMMENT '',
 agent_id VARCHAR(32) NOT NULL COMMENT 'Agen AIID',
 context_providers JSON COMMENT 'Konfigurasi',
 creator BIGINT COMMENT 'Buat',
 created_at DATETIME COMMENT 'BuatWaktu',
 updater BIGINT COMMENT 'Perbarui',
 updated_at DATETIME COMMENT 'PerbaruiWaktu',
    PRIMARY KEY (id),
    INDEX idx_agent_id (agent_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='Agen AIKonfigurasi';
