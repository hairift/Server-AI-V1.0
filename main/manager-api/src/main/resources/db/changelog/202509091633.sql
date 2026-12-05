-- Qwen3-ASR-FlashPengenalan Suara (ASR)Konfigurasi
delete from `ai_model_provider` where id = 'SYSTEM_ASR_Qwen3Flash';
INSERT INTO `ai_model_provider` (`id`, `model_type`, `provider_code`, `name`, `fields`, `sort`, `creator`, `create_date`, `updater`, `update_date`) VALUES
('SYSTEM_ASR_Qwen3Flash', 'ASR', 'qwen3_asr_flash', 'Qwen3-ASR-FlashPengenalan Suara (ASR)', '[{"key":"api_key","label":"APIKunci API","type":"password"},{"key":"base_url","label":"Alamat","type":"string"},{"key":"model_name","label":"Nama","type":"string"},{"key":"output_dir","label":"Direktori","type":"string"}]', 17, 1, NOW(), 1, NOW());

delete from `ai_model_config` where id = 'ASR_Qwen3Flash';
INSERT INTO `ai_model_config` VALUES ('ASR_Qwen3Flash', 'ASR', 'Qwen3-ASR-Flash', 'Pengenalan Suara (ASR)', 0, 1, '{"type": "qwen3_asr_flash", "api_key": "", "base_url": "https://dashscope.aliyuncs.com/compatible-mode/v1", "model_name": "qwen3-asr-flash", "output_dir": "tmp/", "enable_lid": true, "enable_itn": true}', 'https://help.aliyun.com/zh/bailian/', 'Bahasa, , ', 20, NULL, NULL, NULL, NULL);

-- PerbaruiQwen3-ASR-FlashKonfigurasi ModelDokumen
UPDATE `ai_model_config` SET 
`doc_link` = 'https://bailian.console.aliyun.com/?apiKey=1&tab=doc#/doc/?type=model&url=2979031',
`remark` = 'Qwen3-ASR-FlashKonfigurasi: 
1. Masukhttps://bailian.console.aliyun.com/
2. BuatAPI-KEY https://bailian.console.aliyun.com/#/api-key
3.Qwen3-ASR-Flash, Bahasa, , 
' WHERE `id` = 'ASR_Qwen3Flash';
