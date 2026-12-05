-- 
CREATE TABLE IF NOT EXISTS ai_agent_tag (
 id VARCHAR(32) NOT NULL COMMENT '',
 tag_name VARCHAR(64) NOT NULL COMMENT 'Nama',
 sort INT UNSIGNED DEFAULT 0 COMMENT '',
 creator BIGINT COMMENT 'Buat',
 created_at DATETIME COMMENT 'BuatWaktu',
 updater BIGINT COMMENT 'Perbarui',
 updated_at DATETIME COMMENT 'PerbaruiWaktu',
 deleted TINYINT DEFAULT 0 COMMENT 'Hapus',
    PRIMARY KEY (id),
    UNIQUE KEY uk_tag_name (tag_name),
    INDEX idx_sort (sort)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='Agen AI';

-- Agen AI
CREATE TABLE IF NOT EXISTS ai_agent_tag_relation (
 id VARCHAR(32) NOT NULL COMMENT '',
 agent_id VARCHAR(32) NOT NULL COMMENT 'Agen AIID',
 tag_id VARCHAR(32) NOT NULL COMMENT 'ID',
 creator BIGINT COMMENT 'Buat',
 created_at DATETIME COMMENT 'BuatWaktu',
 updater BIGINT COMMENT 'Perbarui',
 updated_at DATETIME COMMENT 'PerbaruiWaktu',
    PRIMARY KEY (id),
    UNIQUE KEY uk_agent_tag (agent_id, tag_id),
    INDEX idx_agent_id (agent_id),
    INDEX idx_tag_id (tag_id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='Agen AI';
