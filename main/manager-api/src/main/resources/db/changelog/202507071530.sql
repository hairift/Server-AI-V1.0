-- TTSPenyedia
delete from `ai_model_provider` where id = 'SYSTEM_TTS_AliyunStreamTTS';
INSERT INTO `ai_model_provider` (`id`, `model_type`, `provider_code`, `name`, `fields`, `sort`, `creator`, `create_date`, `updater`, `update_date`) VALUES
('SYSTEM_TTS_AliyunStreamTTS', 'TTS', 'aliyun_stream', 'Sintesis Suara (TTS)()', '[{"key":"appkey","label":"AppKey","type":"string"},{"key":"token","label":"Token","type":"string"},{"key":"access_key_id","label":"AccessKey ID","type":"string"},{"key":"access_key_secret","label":"AccessKey Secret","type":"string"},{"key":"host","label":"Alamat","type":"string"},{"key":"voice","label":"DefaultSuara","type":"string"},{"key":"format","label":"AudioFormat","type":"string"},{"key":"sample_rate","label":"","type":"number"},{"key":"volume","label":"","type":"number"},{"key":"speech_rate","label":"","type":"number"},{"key":"pitch_rate","label":"","type":"number"},{"key":"output_dir","label":"Direktori","type":"string"}]', 15, 1, NOW(), 1, NOW());

-- TTSKonfigurasi Model
delete from `ai_model_config` where id = 'TTS_AliyunStreamTTS';
INSERT INTO `ai_model_config` VALUES ('TTS_AliyunStreamTTS', 'TTS', 'AliyunStreamTTS', 'Sintesis Suara (TTS)()', 0, 1, '{\"type\": \"aliyun_stream\", \"appkey\": \"\", \"token\": \"\", \"access_key_id\": \"\", \"access_key_secret\": \"\", \"host\": \"nls-gateway-cn-beijing.aliyuncs.com\", \"voice\": \"longxiaochun\", \"format\": \"pcm\", \"sample_rate\": 16000, \"volume\": 50, \"speech_rate\": 0, \"pitch_rate\": 0, \"output_dir\": \"tmp/\"}', NULL, NULL, 18, NULL, NULL, NULL, NULL);

-- PerbaruiTTSKonfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = 'https://nls-portal.console.aliyun.com/',
`remark` = 'TTSKonfigurasi: 
1. TTS()TTS: TTS, ()TTS
2. TTS, 
3. BuatAmbilAutentikasi
4. CosyVoiceLLMSuara, 
5. , , Parameter
Silakan : 
1. https://nls-portal.console.aliyun.com/ 
2. https://nls-portal.console.aliyun.com/applist BuatAmbilappkey
3. https://nls-portal.console.aliyun.com/overview Ambiltoken(Konfigurasiaccess_key_idaccess_key_secretAmbil)
4. token, Konfigurasiaccess_key_idaccess_key_secret
5. , Server
6. voiceParameterCosyVoiceLLMSuara, longxiaochun, longyueyue
ParameterKonfigurasi, Silakan : https://help.aliyun.com/zh/isi/developer-reference/real-time-speech-synthesis
' WHERE `id` = 'TTS_AliyunStreamTTS';

-- TTSSuara
delete from `ai_tts_voice` where tts_model_id = 'TTS_AliyunStreamTTS';
-- 
INSERT INTO `ai_tts_voice` VALUES ('TTS_AliyunStreamTTS_0001', 'TTS_AliyunStreamTTS', '-', 'longxiaochun', '', NULL, NULL, NULL, NULL, 1, NULL, NULL, NULL, NULL);
INSERT INTO `ai_tts_voice` VALUES ('TTS_AliyunStreamTTS_0002', 'TTS_AliyunStreamTTS', '-', 'longxiaoxia', '', NULL, NULL, NULL, NULL, 2, NULL, NULL, NULL, NULL);
INSERT INTO `ai_tts_voice` VALUES ('TTS_AliyunStreamTTS_0003', 'TTS_AliyunStreamTTS', '-', 'longmei', '', NULL, NULL, NULL, NULL, 3, NULL, NULL, NULL, NULL);
INSERT INTO `ai_tts_voice` VALUES ('TTS_AliyunStreamTTS_0004', 'TTS_AliyunStreamTTS', '-', 'longgui', '', NULL, NULL, NULL, NULL, 4, NULL, NULL, NULL, NULL);
-- 
INSERT INTO `ai_tts_voice` VALUES ('TTS_AliyunStreamTTS_0005', 'TTS_AliyunStreamTTS', '-', 'longyu', '', NULL, NULL, NULL, NULL, 5, NULL, NULL, NULL, NULL);
INSERT INTO `ai_tts_voice` VALUES ('TTS_AliyunStreamTTS_0006', 'TTS_AliyunStreamTTS', '-', 'longjiao', '', NULL, NULL, NULL, NULL, 6, NULL, NULL, NULL, NULL);
-- 
INSERT INTO `ai_tts_voice` VALUES ('TTS_AliyunStreamTTS_0007', 'TTS_AliyunStreamTTS', '-', 'longchen', '', NULL, NULL, NULL, NULL, 7, NULL, NULL, NULL, NULL);
INSERT INTO `ai_tts_voice` VALUES ('TTS_AliyunStreamTTS_0008', 'TTS_AliyunStreamTTS', '-', 'longxiu', '', NULL, NULL, NULL, NULL, 8, NULL, NULL, NULL, NULL);
INSERT INTO `ai_tts_voice` VALUES ('TTS_AliyunStreamTTS_0009', 'TTS_AliyunStreamTTS', '-', 'longcheng', '', NULL, NULL, NULL, NULL, 9, NULL, NULL, NULL, NULL);
INSERT INTO `ai_tts_voice` VALUES ('TTS_AliyunStreamTTS_0010', 'TTS_AliyunStreamTTS', '-', 'longzhe', '', NULL, NULL, NULL, NULL, 10, NULL, NULL, NULL, NULL);
-- 
INSERT INTO `ai_tts_voice` VALUES ('TTS_AliyunStreamTTS_0011', 'TTS_AliyunStreamTTS', 'Bella2.0-', 'loongbella', '', NULL, NULL, NULL, NULL, 11, NULL, NULL, NULL, NULL);
INSERT INTO `ai_tts_voice` VALUES ('TTS_AliyunStreamTTS_0012', 'TTS_AliyunStreamTTS', 'Stella2.0-', 'loongstella', '', NULL, NULL, NULL, NULL, 12, NULL, NULL, NULL, NULL);
INSERT INTO `ai_tts_voice` VALUES ('TTS_AliyunStreamTTS_0013', 'TTS_AliyunStreamTTS', '-', 'longshu', '', NULL, NULL, NULL, NULL, 13, NULL, NULL, NULL, NULL);
INSERT INTO `ai_tts_voice` VALUES ('TTS_AliyunStreamTTS_0014', 'TTS_AliyunStreamTTS', '-', 'longjing', '', NULL, NULL, NULL, NULL, 14, NULL, NULL, NULL, NULL);
-- Suara
INSERT INTO `ai_tts_voice` VALUES ('TTS_AliyunStreamTTS_0015', 'TTS_AliyunStreamTTS', '-', 'longqi', '', NULL, NULL, NULL, NULL, 15, NULL, NULL, NULL, NULL);
INSERT INTO `ai_tts_voice` VALUES ('TTS_AliyunStreamTTS_0016', 'TTS_AliyunStreamTTS', '-', 'longhua', '', NULL, NULL, NULL, NULL, 16, NULL, NULL, NULL, NULL);
INSERT INTO `ai_tts_voice` VALUES ('TTS_AliyunStreamTTS_0017', 'TTS_AliyunStreamTTS', '-', 'longwu', '', NULL, NULL, NULL, NULL, 17, NULL, NULL, NULL, NULL);
INSERT INTO `ai_tts_voice` VALUES ('TTS_AliyunStreamTTS_0018', 'TTS_AliyunStreamTTS', '-', 'longdachui', '', NULL, NULL, NULL, NULL, 18, NULL, NULL, NULL, NULL);
-- 
INSERT INTO `ai_tts_voice` VALUES ('TTS_AliyunStreamTTS_0019', 'TTS_AliyunStreamTTS', '-', 'longjiayi', '', NULL, NULL, NULL, NULL, 19, NULL, NULL, NULL, NULL);
INSERT INTO `ai_tts_voice` VALUES ('TTS_AliyunStreamTTS_0020', 'TTS_AliyunStreamTTS', '-', 'longtao', '', NULL, NULL, NULL, NULL, 20, NULL, NULL, NULL, NULL);
