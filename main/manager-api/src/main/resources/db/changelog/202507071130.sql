-- ASRPenyedia
delete from `ai_model_provider` where id = 'SYSTEM_ASR_AliyunStreamASR';
INSERT INTO `ai_model_provider` (`id`, `model_type`, `provider_code`, `name`, `fields`, `sort`, `creator`, `create_date`, `updater`, `update_date`) VALUES
('SYSTEM_ASR_AliyunStreamASR', 'ASR', 'aliyun_stream', 'Pengenalan Suara (ASR)()', '[{"key":"appkey","label":"AppKey","type":"string"},{"key":"token","label":"Token","type":"string"},{"key":"access_key_id","label":"AccessKey ID","type":"string"},{"key":"access_key_secret","label":"AccessKey Secret","type":"string"},{"key":"host","label":"Alamat","type":"string"},{"key":"max_sentence_silence","label":"Waktu","type":"number"},{"key":"output_dir","label":"Direktori","type":"string"}]', 6, 1, NOW(), 1, NOW());

-- ASRKonfigurasi Model
delete from `ai_model_config` where id = 'ASR_AliyunStreamASR';
INSERT INTO `ai_model_config` VALUES ('ASR_AliyunStreamASR', 'ASR', 'AliyunStreamASR', 'Pengenalan Suara (ASR)()', 0, 1, '{\"type\": \"aliyun_stream\", \"appkey\": \"\", \"token\": \"\", \"access_key_id\": \"\", \"access_key_secret\": \"\", \"host\": \"nls-gateway-cn-shanghai.aliyuncs.com\", \"max_sentence_silence\": 800, \"output_dir\": \"tmp/\"}', NULL, NULL, 8, NULL, NULL, NULL, NULL);

-- PerbaruiASRKonfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = 'https://nls-portal.console.aliyun.com/',
`remark` = 'ASRKonfigurasi: 
1. ASR()ASR: ASR, ()ASR
2. ASR, 
3. BuatAmbilAutentikasi
4. Pengenalan Suara (ASR), Teks
5. Koneksi, BerkasSimpantmp/Direktori
Silakan : 
1. https://nls-portal.console.aliyun.com/ 
2. https://nls-portal.console.aliyun.com/applist BuatAmbilappkey
3. https://nls-portal.console.aliyun.com/overview Ambiltoken(Konfigurasiaccess_key_idaccess_key_secretAmbil)
4. token, Konfigurasiaccess_key_idaccess_key_secret
5. max_sentence_silenceParameterWaktu(), Default800ms
ParameterKonfigurasi, Silakan : https://help.aliyun.com/zh/isi/developer-reference/real-time-speech-recognition
' WHERE `id` = 'ASR_AliyunStreamASR';
