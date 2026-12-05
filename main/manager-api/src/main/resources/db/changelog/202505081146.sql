-- ASRKonfigurasi Model
delete from `ai_model_config` where `id` = 'ASR_BaiduASR';
INSERT INTO `ai_model_config` VALUES ('ASR_BaiduASR', 'ASR', 'BaiduASR', 'Pengenalan Suara (ASR)', 0, 1, '{\"type\": \"baidu\", \"app_id\": \"\", \"api_key\": \"\", \"secret_key\": \"\", \"dev_pid\": 1537, \"output_dir\": \"tmp/\"}', NULL, NULL, 7, NULL, NULL, NULL, NULL);


-- ASRPenyedia
delete from `ai_model_provider` where `id` = 'SYSTEM_ASR_BaiduASR';
INSERT INTO `ai_model_provider` (`id`, `model_type`, `provider_code`, `name`, `fields`, `sort`, `creator`, `create_date`, `updater`, `update_date`) VALUES
('SYSTEM_ASR_BaiduASR', 'ASR', 'baidu', 'Pengenalan Suara (ASR)', '[{"key":"app_id","label":"AppID","type":"string"},{"key":"api_key","label":"API Key","type":"string"},{"key":"secret_key","label":"Secret Key","type":"string"},{"key":"dev_pid","label":"BahasaParameter","type":"number"},{"key":"output_dir","label":"Direktori","type":"string"}]', 7, 1, NOW(), 1, NOW());


-- PerbaruiASRKonfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = 'https://console.bce.baidu.com/ai-engine/old/#/ai/speech/app/list',
`remark` = 'ASRKonfigurasi: 
1. https://console.bce.baidu.com/ai-engine/old/#/ai/speech/app/list
2. Buat
3. AmbilAppID, API KeySecret Key
4. File Konfigurasi
: https://console.bce.baidu.com/ai-engine/old/#/ai/speech/overview/resource/list
BahasaParameter: https://ai.baidu.com/ai-doc/SPEECH/0lbxfnc9b
' WHERE `id` = 'ASR_BaiduASR';

-- PerbaruiPenyedia
update `ai_model_provider` set `fields` = 
'[{"key":"appid","label":"ID","type":"string"},{"key":"access_token","label":"Token","type":"string"},{"key":"cluster","label":"","type":"string"},{"key":"boosting_table_name","label":"BerkasNama","type":"string"},{"key":"correct_table_name","label":"BerkasNama","type":"string"},{"key":"output_dir","label":"Direktori","type":"string"}]'
where `id` = 'SYSTEM_ASR_DoubaoASR';

-- PerbaruiASRKonfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = 'https://console.volcengine.com/speech/app',
`remark` = 'ASRKonfigurasi: 
1. BuatAmbilappidaccess_token
2. Pengenalan Suara (ASR)
3. Koneksi
4. BerkasSimpantmp/Direktori
Silakan : 
1. https://console.volcengine.com/speech/app
2. Buat
3. Ambilappidaccess_token
4. File Konfigurasi
, Silakan : https://www.volcengine.com/docs/6561/155738
' WHERE `id` = 'ASR_DoubaoASR';