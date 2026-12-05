-- Pengenalan Suara (ASR)Konfigurasi
delete from `ai_model_provider` where id = 'SYSTEM_ASR_XunfeiStream';
INSERT INTO `ai_model_provider` (`id`, `model_type`, `provider_code`, `name`, `fields`, `sort`, `creator`, `create_date`, `updater`, `update_date`) VALUES
('SYSTEM_ASR_XunfeiStream', 'ASR', 'xunfei_stream', 'Pengenalan Suara (ASR)', '[{"key":"app_id","label":"ID","type":"string"},{"key":"api_key","label":"API_KEY","type":"password"},{"key":"api_secret","label":"API_SECRET","type":"password"},{"key":"domain","label":"","type":"string"},{"key":"language","label":"Bahasa","type":"string"},{"key":"accent","label":"","type":"string"},{"key":"dwa","label":"","type":"string"},{"key":"output_dir","label":"Direktori","type":"string"}]', 18, 1, NOW(), 1, NOW());

delete from `ai_model_config` where id = 'ASR_XunfeiStream';
INSERT INTO `ai_model_config` VALUES ('ASR_XunfeiStream', 'ASR', 'Pengenalan Suara (ASR)', 'Pengenalan Suara (ASR)', 0, 1, '{"type": "xunfei_stream", "app_id": "", "api_key": "", "api_secret": "", "domain": "slm", "language": "zh_cn", "accent": "mandarin", "dwa": "wpgs", "output_dir": "tmp/"}', 'https://www.xfyun.cn/doc/spark/spark_zh_iat.html', 'Pengenalan Suara (ASR), ', 21, NULL, NULL, NULL, NULL);

-- PerbaruiPengenalan Suara (ASR)Konfigurasi ModelDokumen
UPDATE `ai_model_config` SET
`doc_link` = 'https://www.xfyun.cn/doc/spark/spark_zh_iat.html',
`remark` = 'Pengenalan Suara (ASR)Konfigurasi: 
1. Masuk https://www.xfyun.cn/
2. BuatPengenalan Suara (ASR)AmbilAPPID, APISecret, APIKey
3. Parameter: 
 - app_id: ID, Buat
 - api_key: APIKunci API, 
 - api_secret: APIKunci API, 
 - domain: , Defaultslm()
 - language: Bahasa, Defaultzh_cn()
 - accent: Tipe, Defaultmandarin(), cantonese()
 - dwa: , Defaultwpgs(Aktifkan)
 - output_dir: AudioBerkasDirektori, Defaulttmp/
4. , 
5. Bahasa
' WHERE `id` = 'ASR_XunfeiStream';