-- VLLMPenyedia
delete from `ai_model_provider` where id = 'SYSTEM_ASR_DoubaoStreamASR';
INSERT INTO `ai_model_provider` (`id`, `model_type`, `provider_code`, `name`, `fields`, `sort`, `creator`, `create_date`, `updater`, `update_date`) VALUES
('SYSTEM_ASR_DoubaoStreamASR', 'ASR', 'doubao_stream', 'Pengenalan Suara (ASR)()', '[{"key":"appid","label":"ID","type":"string"},{"key":"access_token","label":"Token","type":"string"},{"key":"cluster","label":"","type":"string"},{"key":"boosting_table_name","label":"BerkasNama","type":"string"},{"key":"correct_table_name","label":"BerkasNama","type":"string"},{"key":"output_dir","label":"Direktori","type":"string"}]', 3, 1, NOW(), 1, NOW());


-- VLLMKonfigurasi Model
delete from `ai_model_config` where id = 'ASR_DoubaoStreamASR';
INSERT INTO `ai_model_config` VALUES ('ASR_DoubaoStreamASR', 'ASR', 'DoubaoStreamASR', 'Pengenalan Suara (ASR)()', 0, 1, '{\"type\": \"doubao_stream\", \"appid\": \"\", \"access_token\": \"\", \"cluster\": \"volcengine_input_common\", \"output_dir\": \"tmp/\"}', NULL, NULL, 3, NULL, NULL, NULL, NULL);


-- PerbaruiASRKonfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = 'https://console.volcengine.com/speech/app',
`remark` = 'ASRKonfigurasi: 
1. ASR()ASR: ASR, ()ASR
2. , ()ASRLLM, 
3. BuatAmbilappidaccess_token
4. Pengenalan Suara (ASR)
5. Koneksi
6. BerkasSimpantmp/Direktori
Silakan : 
1. https://console.volcengine.com/speech/app
2. Buat
3. Ambilappidaccess_token
4. File Konfigurasi
, Silakan : https://www.volcengine.com/docs/6561/155738
' WHERE `id` = 'ASR_DoubaoASR';

UPDATE `ai_model_config` SET 
`doc_link` = 'https://console.volcengine.com/speech/app',
`remark` = 'ASRKonfigurasi: 
1. ASR()ASR: ASR, ()ASR
2. , ()ASRLLM, 
3. BuatAmbilappidaccess_token
4. Pengenalan Suara (ASR)
5. Koneksi
6. BerkasSimpantmp/Direktori
Silakan : 
1. https://console.volcengine.com/speech/app
2. Buat
3. Ambilappidaccess_token
4. File Konfigurasi
, Silakan : https://www.volcengine.com/docs/6561/155738
' WHERE `id` = 'ASR_DoubaoStreamASR';
