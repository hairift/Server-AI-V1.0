-- Basis Pengetahuan
DROP TABLE IF EXISTS `ai_rag_dataset`;
CREATE TABLE `ai_rag_dataset` (
 `id` VARCHAR(32) NOT NULL COMMENT '',
 `dataset_id` VARCHAR(64) NOT NULL COMMENT 'Basis PengetahuanID',
 `rag_model_id` VARCHAR(64) COMMENT 'RAGKonfigurasi ModelID',
 `name` VARCHAR(100) NOT NULL COMMENT 'Basis PengetahuanNama',
 `description` TEXT COMMENT 'Basis PengetahuanDeskripsi',
 `status` TINYINT(1) DEFAULT 1 COMMENT 'Status: 0 1Aktif',
 `creator` BIGINT COMMENT 'Buat',
 `created_at` DATETIME COMMENT 'BuatWaktu',
 `updater` BIGINT COMMENT 'Perbarui',
 `updated_at` DATETIME COMMENT 'PerbaruiWaktu',
    PRIMARY KEY (`id`),
    UNIQUE KEY `uk_dataset_id` (`dataset_id`),
    INDEX `idx_ai_rag_dataset_status` (`status`),
    INDEX `idx_ai_rag_dataset_creator` (`creator`),
    INDEX `idx_ai_rag_dataset_created_at` (`created_at`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='Basis Pengetahuan';