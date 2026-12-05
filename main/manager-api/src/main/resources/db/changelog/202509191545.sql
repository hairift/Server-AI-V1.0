-- TTSPenyedia
delete from `ai_model_provider` where id = 'SYSTEM_TTS_XunFeiStreamTTS';
INSERT INTO `ai_model_provider` (`id`, `model_type`, `provider_code`, `name`, `fields`, `sort`, `creator`, `create_date`, `updater`, `update_date`) VALUES
('SYSTEM_TTS_XunFeiStreamTTS', 'TTS', 'xunfei_stream', 'Sintesis Suara (TTS)', '[{"key":"app_id","label":"APP_ID","type":"string"},{"key":"api_secret","label":"API_Secret","type":"string"},{"key":"api_key","label":"APIKunci API","type":"string"},{"key":"output_dir","label":"Direktori","type":"string"},{"key":"voice","label":"Suara","type":"string"},{"key":"format","label":"AudioFormat","type":"string"},{"key":"sample_rate","label":"","type":"number"},{"key": "volume", "type": "number", "label": ""},{"key": "speed", "type": "number", "label": ""},{"key": "pitch", "type": "number", "label": ""},{"key": "oral_level", "type": "number", "label": ""},{"key": "spark_assist", "type": "number", "label": ""},{"key": "stop_split", "type": "number", "label": ""},{"key": "remain", "type": "number", "label": ""}]', 20, 1, NOW(), 1, NOW());

-- TTSKonfigurasi Model
delete from `ai_model_config` where id = 'TTS_XunFeiStreamTTS';
INSERT INTO `ai_model_config` VALUES ('TTS_XunFeiStreamTTS', 'TTS', 'XunFeiStreamTTS', 'Sintesis Suara (TTS)', 0, 1, '{\"type\": \"xunfei_stream\", \"app_id\": \"\", \"api_secret\": \"\", \"api_key\": \"\", \"output_dir\": \"tmp/\", \"voice\": \"x5_lingxiaoxuan_flow\", \"format\": \"raw\", \"sample_rate\": 24000, \"volume\": 50, \"speed\": 50, \"pitch\": 50, \"oral_level\": \"mid\", \"spark_assist\": 1, \"stop_split\": 0, \"remain\": 0}', NULL, NULL, 23, NULL, NULL, NULL, NULL);

-- PerbaruiTTSKonfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = 'https://console.xfyun.cn/app/myapp',
`remark` = 'TTS: 
1. Masuk https://console.xfyun.cn/app/myapp Buat
2. AmbilapiKonfigurasi https://console.xfyun.cn/services/uts
3. (APPID) : https://console.xfyun.cn/services/uts
5. , 
6. AudioParameter : V5Suaratidak didukungKonfigurasi
7. , , Parameter
' WHERE `id` = 'TTS_XunFeiStreamTTS';

-- TTSSuara
delete from `ai_tts_voice` where tts_model_id = 'TTS_XunFeiStreamTTS';

-- Peran
INSERT INTO `ai_tts_voice` VALUES ('TTS_XunFeiStreamTTS_0001', 'TTS_XunFeiStreamTTS', '', 'x5_lingxiaoxuan_flow', '', NULL, NULL, NULL, NULL, 1, NULL, NULL, NULL, NULL);
INSERT INTO `ai_tts_voice` VALUES ('TTS_XunFeiStreamTTS_0002', 'TTS_XunFeiStreamTTS', '', 'x5_lingfeiyi_flow', '', NULL, NULL, NULL, NULL, 2, NULL, NULL, NULL, NULL);
INSERT INTO `ai_tts_voice` VALUES ('TTS_XunFeiStreamTTS_0003', 'TTS_XunFeiStreamTTS', '', 'x5_lingxiaoyue_flow', '', NULL, NULL, NULL, NULL, 3, NULL, NULL, NULL, NULL);
INSERT INTO `ai_tts_voice` VALUES ('TTS_XunFeiStreamTTS_0004', 'TTS_XunFeiStreamTTS', '', 'x5_lingyuzhao_flow', '', NULL, NULL, NULL, NULL, 4, NULL, NULL, NULL, NULL);
INSERT INTO `ai_tts_voice` VALUES ('TTS_XunFeiStreamTTS_0005', 'TTS_XunFeiStreamTTS', '', 'x5_lingyuyan_flow', '', NULL, NULL, NULL, NULL, 5, NULL, NULL, NULL, NULL);

-- PeranSuara
INSERT INTO `ai_tts_voice` VALUES ('TTS_XunFeiStreamTTS_0006', 'TTS_XunFeiStreamTTS', '', 'x4_lingfeizhe_oral', '', NULL, NULL, NULL, NULL, 6, NULL, NULL, NULL, NULL);
INSERT INTO `ai_tts_voice` VALUES ('TTS_XunFeiStreamTTS_0007', 'TTS_XunFeiStreamTTS', '', 'x4_lingxiaoli_oral', '', NULL, NULL, NULL, NULL, 7, NULL, NULL, NULL, NULL);
INSERT INTO `ai_tts_voice` VALUES ('TTS_XunFeiStreamTTS_0008', 'TTS_XunFeiStreamTTS', '', 'x5_lingxiaotang_flow', '', NULL, NULL, NULL, NULL, 8, NULL, NULL, NULL, NULL);
INSERT INTO `ai_tts_voice` VALUES ('TTS_XunFeiStreamTTS_0009', 'TTS_XunFeiStreamTTS', '', 'x4_lingxiaoqi_oral', '', NULL, NULL, NULL, NULL, 9, NULL, NULL, NULL, NULL);
INSERT INTO `ai_tts_voice` VALUES ('TTS_XunFeiStreamTTS_0010', 'TTS_XunFeiStreamTTS', '-', 'x4_lingyouyou_oral', '', NULL, NULL, NULL, NULL, 10, NULL, NULL, NULL, NULL);
INSERT INTO `ai_tts_voice` VALUES ('TTS_XunFeiStreamTTS_0011', 'TTS_XunFeiStreamTTS', '', 'x4_zijin_oral', '', NULL, NULL, NULL, NULL, 11, NULL, NULL, NULL, NULL);
INSERT INTO `ai_tts_voice` VALUES ('TTS_XunFeiStreamTTS_0012', 'TTS_XunFeiStreamTTS', '', 'x4_ziyang_oral', '', NULL, NULL, NULL, NULL, 12, NULL, NULL, NULL, NULL);
INSERT INTO `ai_tts_voice` VALUES ('TTS_XunFeiStreamTTS_0013', 'TTS_XunFeiStreamTTS', 'Grant', 'x5_EnUs_Grant_flow', '', NULL, NULL, NULL, NULL, 13, NULL, NULL, NULL, NULL);
INSERT INTO `ai_tts_voice` VALUES ('TTS_XunFeiStreamTTS_0014', 'TTS_XunFeiStreamTTS', 'Lila', 'x5_EnUs_Lila_flow', '', NULL, NULL, NULL, NULL, 14, NULL, NULL, NULL, NULL);
