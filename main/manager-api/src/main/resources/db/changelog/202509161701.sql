-- TTS Penyedia
delete from `ai_model_provider` where id = 'SYSTEM_TTS_AliBLStreamTTS';
INSERT INTO `ai_model_provider` (`id`, `model_type`, `provider_code`, `name`, `fields`, `sort`, `creator`, `create_date`, `updater`, `update_date`) VALUES
('SYSTEM_TTS_AliBLStreamTTS', 'TTS', 'alibl_stream', 'Sintesis Suara (TTS)', '[{"key":"api_key","label":"APIKunci API","type":"string"},{"key":"output_dir","label":"Direktori","type":"string"},{"key":"model","label":"","type":"string"},{"key":"voice","label":"Suara","type":"string"},{"key":"format","label":"AudioFormat","type":"string"},{"key":"sample_rate","label":"","type":"number"},{"key": "volume", "type": "number", "label": ""},{"key": "rate", "type": "number", "label": ""},{"key": "pitch", "type": "number", "label": ""}]', 19, 1, NOW(), 1, NOW());

-- TTSKonfigurasi Model
delete from `ai_model_config` where id = 'TTS_AliBLStreamTTS';
INSERT INTO `ai_model_config` VALUES ('TTS_AliBLStreamTTS', 'TTS', 'AliBLStreamTTS', 'Sintesis Suara (TTS)', 0, 1, '{\"type\": \"alibl_stream\", \"appkey\": \"\", \"output_dir\": \"tmp/\", \"model\": \"cosyvoice-v2\", \"voice\": \"longcheng_v2\", \"format\": \"pcm\", \"sample_rate\": 24000, \"volume\": 50, \"rate\": 1, \"pitch\": 1}', NULL, NULL, 22, NULL, NULL, NULL, NULL);

-- PerbaruiTTSKonfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = 'https://bailian.console.aliyun.com/?apiKey=1#/api-key',
`remark` = 'TTS: 
1. https://bailian.console.aliyun.com/?apiKey=1#/api-key BuatAmbilappkey
2. , 
3. SuaraAudioParameter
4. CosyVoice-V3LLMSuara, (0.4/)
5. , , Parameter
6. CosyVoice-V3TipeSuara, Silakan 
' WHERE `id` = 'TTS_AliBLStreamTTS';

-- TTSSuara
delete from `ai_tts_voice` where tts_model_id = 'TTS_AliBLStreamTTS';

-- 
INSERT INTO `ai_tts_voice` VALUES ('TTS_AliBLStreamTTS_0001', 'TTS_AliBLStreamTTS', '-', 'longxiaochun_v2', '', NULL, NULL, NULL, NULL, 1, NULL, NULL, NULL, NULL);
INSERT INTO `ai_tts_voice` VALUES ('TTS_AliBLStreamTTS_0002', 'TTS_AliBLStreamTTS', '-', 'longxiaoxia_v2', '', NULL, NULL, NULL, NULL, 2, NULL, NULL, NULL, NULL);

-- 
INSERT INTO `ai_tts_voice` VALUES ('TTS_AliBLStreamTTS_0003', 'TTS_AliBLStreamTTS', '-', 'longanran', '', NULL, NULL, NULL, NULL, 3, NULL, NULL, NULL, NULL);
INSERT INTO `ai_tts_voice` VALUES ('TTS_AliBLStreamTTS_0004', 'TTS_AliBLStreamTTS', '-', 'longanxuan', '', NULL, NULL, NULL, NULL, 4, NULL, NULL, NULL, NULL);

-- 
INSERT INTO `ai_tts_voice` VALUES ('TTS_AliBLStreamTTS_0005', 'TTS_AliBLStreamTTS', '-', 'longhan_v2', '', NULL, NULL, NULL, NULL, 5, NULL, NULL, NULL, NULL);
INSERT INTO `ai_tts_voice` VALUES ('TTS_AliBLStreamTTS_0006', 'TTS_AliBLStreamTTS', '-', 'longyan_v2', '', NULL, NULL, NULL, NULL, 6, NULL, NULL, NULL, NULL);
INSERT INTO `ai_tts_voice` VALUES ('TTS_AliBLStreamTTS_0007', 'TTS_AliBLStreamTTS', '-', 'longfeifei_v2', '', NULL, NULL, NULL, NULL, 7, NULL, NULL, NULL, NULL);

-- 
INSERT INTO `ai_tts_voice` VALUES ('TTS_AliBLStreamTTS_0008', 'TTS_AliBLStreamTTS', '-', 'longlaotie_v2', '()', NULL, NULL, NULL, NULL, 8, NULL, NULL, NULL, NULL);
INSERT INTO `ai_tts_voice` VALUES ('TTS_AliBLStreamTTS_0009', 'TTS_AliBLStreamTTS', '-', 'longjiayi_v2', '()', NULL, NULL, NULL, NULL, 9, NULL, NULL, NULL, NULL);

-- 
INSERT INTO `ai_tts_voice` VALUES ('TTS_AliBLStreamTTS_0010', 'TTS_AliBLStreamTTS', '-', 'longjielidou_v2', '', NULL, NULL, NULL, NULL, 10, NULL, NULL, NULL, NULL);
INSERT INTO `ai_tts_voice` VALUES ('TTS_AliBLStreamTTS_0011', 'TTS_AliBLStreamTTS', '-', 'longling_v2', '', NULL, NULL, NULL, NULL, 11, NULL, NULL, NULL, NULL);

-- 
INSERT INTO `ai_tts_voice` VALUES ('TTS_AliBLStreamTTS_0012', 'TTS_AliBLStreamTTS', '-', 'libai_v2', '', NULL, NULL, NULL, NULL, 12, NULL, NULL, NULL, NULL);

-- 
INSERT INTO `ai_tts_voice` VALUES ('TTS_AliBLStreamTTS_0013', 'TTS_AliBLStreamTTS', 'loongeva-', 'loongeva_v2', '', NULL, NULL, NULL, NULL, 13, NULL, NULL, NULL, NULL);
INSERT INTO `ai_tts_voice` VALUES ('TTS_AliBLStreamTTS_0014', 'TTS_AliBLStreamTTS', 'loongbrian-', 'loongbrian_v2', '', NULL, NULL, NULL, NULL, 14, NULL, NULL, NULL, NULL);
INSERT INTO `ai_tts_voice` VALUES ('TTS_AliBLStreamTTS_0015', 'TTS_AliBLStreamTTS', 'loongkyong-', 'loongkyong_v2', '', NULL, NULL, NULL, NULL, 15, NULL, NULL, NULL, NULL);
INSERT INTO `ai_tts_voice` VALUES ('TTS_AliBLStreamTTS_0016', 'TTS_AliBLStreamTTS', 'loongtomoka-', 'loongtomoka_v2', '', NULL, NULL, NULL, NULL, 16, NULL, NULL, NULL, NULL);
INSERT INTO `ai_tts_voice` VALUES ('TTS_AliBLStreamTTS_0017', 'TTS_AliBLStreamTTS', 'loongtomoya-', 'loongtomoya_v2', '', NULL, NULL, NULL, NULL, 17, NULL, NULL, NULL, NULL);