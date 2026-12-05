-- Konfigurasi
ALTER TABLE `ai_agent` 
ADD COLUMN `chat_history_conf` tinyint NOT NULL DEFAULT 0 COMMENT 'Konfigurasi(0 1Teks 2Teks)' AFTER `system_prompt`;

ALTER TABLE `ai_agent_template` 
ADD COLUMN `chat_history_conf` tinyint NOT NULL DEFAULT 0 COMMENT 'Konfigurasi(0 1Teks 2Teks)' AFTER `system_prompt`;