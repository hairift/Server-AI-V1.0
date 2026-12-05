-- LinkeraiTTSPenyediaKonfigurasi Model
delete from `ai_model_provider` where id = 'SYSTEM_TTS_LinkeraiTTS';
INSERT INTO `ai_model_provider` (`id`, `model_type`, `provider_code`, `name`, `fields`, `sort`, `creator`, `create_date`, `updater`, `update_date`) VALUES
('SYSTEM_TTS_LinkeraiTTS', 'TTS', 'linkerai', 'LinkeraiSintesis Suara (TTS)', '[{"key":"api_url","label":"APIAlamat","type":"string"},{"key":"audio_format","label":"AudioFormat","type":"string"},{"key":"access_token","label":"Token","type":"string"},{"key":"voice","label":"DefaultSuara","type":"string"}]', 14, 1, NOW(), 1, NOW());

delete from `ai_model_config` where id = 'TTS_LinkeraiTTS';
INSERT INTO `ai_model_config` VALUES ('TTS_LinkeraiTTS', 'TTS', 'LinkeraiTTS', 'LinkeraiSintesis Suara (TTS)', 0, 1, '{\"type\": \"linkerai\", \"api_url\": \"https://tts.linkerai.cn/tts\", \"audio_format\": \"pcm\", \"access_token\": \"U4YdYXVfpwWnk2t5Gp822zWPCuORyeJL\", \"voice\": \"OUeAo1mhq6IBExi\"}', NULL, NULL, 17, NULL, NULL, NULL, NULL);

-- LinkeraiTTSKonfigurasi ModelDokumen
UPDATE `ai_model_config` SET 
`doc_link` = 'https://tts.linkerai.cn/docs',
`remark` = 'LinkeraiSintesis Suara (TTS)Konfigurasi: 
1. https://linkerai.cn DaftarAmbilToken
2. Defaultaccess_token, Silakan 
3. , UnggahAudio, voiceParameter
4. voiceParameter, Default' WHERE `id` = 'TTS_LinkeraiTTS';


delete from `ai_tts_voice` where tts_model_id = 'TTS_LinkeraiTTS';
INSERT INTO `ai_tts_voice` VALUES ('TTS_LinkeraiTTS_0001', 'TTS_LinkeraiTTS', '', 'OUeAo1mhq6IBExi', '', NULL, NULL, 1, NULL, NULL, NULL, NULL);
