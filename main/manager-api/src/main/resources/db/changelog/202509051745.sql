-- MinimaxHTTPStream TTS Penyedia
delete from `ai_model_provider` where id = 'SYSTEM_TTS_MinimaxStreamTTS';
INSERT INTO `ai_model_provider` (`id`, `model_type`, `provider_code`, `name`, `fields`, `sort`, `creator`, `create_date`, `updater`, `update_date`) VALUES
('SYSTEM_TTS_MinimaxStreamTTS', 'TTS', 'minimax_httpstream', 'MinimaxSintesis Suara (TTS)', '[{"key":"group_id","label":"ID","type":"string"},{"key":"api_key","label":"APIKunci API","type":"string"},{"key":"model","label":"","type":"string"},{"key":"voice_id","label":"SuaraID","type":"string"},{"key":"output_dir","label":"Direktori","type":"string"},{"key":"voice_setting","label":"Suara","type":"dict","dict_name":"voice_setting"},{"key":"pronunciation_dict","label":"Kamus","type":"dict","dict_name":"pronunciation_dict"},{"key":"audio_setting","label":"Audio","type":"dict","dict_name":"audio_setting"},{"key":"timber_weights","label":"Suara","type":"string"}]', 18, 1, NOW(), 1, NOW());

-- MinimaxTTSKonfigurasi Model
delete from `ai_model_config` where id = 'TTS_MinimaxStreamTTS';
INSERT INTO `ai_model_config` VALUES ('TTS_MinimaxStreamTTS', 'TTS', 'MinimaxStreamTTS', 'MinimaxSintesis Suara (TTS)', 0, 1, '{"type": "minimax_httpstream", "group_id": "", "api_key": "", "model": "speech-01-turbo", "voice_id": "female-shaonv", "output_dir": "tmp/", "voice_setting": {"speed": 1, "vol": 1, "pitch": 0, "emotion": "happy"}, "pronunciation_dict": {"tone": ["Proses/(chu3)(li3)", "/dangerous"]}, "audio_setting": {"sample_rate": 24000, "bitrate": 128000, "format": "pcm", "channel": 1}}', NULL, NULL, 21, NULL, NULL, NULL, NULL);

-- PerbaruiMinimaxTTSKonfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = 'https://platform.minimaxi.com/',
`remark` = 'MinimaxTTSKonfigurasi: 
1. Silakan Minimax API Key
2. Group ID
3. SuaraAudioParameter
4. , 
5. KamusSuara
6. ParameterKonfigurasi: (voice_setting), Kamus(pronunciation_dict), Suara(timber_weights)
 - (speed): [0.5,2], Default1.0, 
 - (vol): (0,10], Default1.0, 
 - (pitch): [-12,12], Default0, 
 - (emotion): , 7: ["happy", "sad", "angry", "fearful", "disgusted", "surprised", "calm"], Parameter speech-2.5-hd-preview, speech-2.5-turbo-preview, speech-02-hd, speech-02-turbo, speech-01-turbo, speech-01-hd 
 - timbre_weightsvoice_id
 - voice_id(PermintaanSuaraid, weightParameter)
 - weight(, 4Suara. [1,100])
' WHERE `id` = 'TTS_MinimaxStreamTTS';

-- MinimaxTTSSuara
delete from `ai_tts_voice` where tts_model_id = 'TTS_MinimaxStreamTTS';

-- DefaultSuara
INSERT INTO `ai_tts_voice` VALUES ('TTS_MinimaxStreamTTS_0001', 'TTS_MinimaxStreamTTS', '', 'female-shaonv', '', NULL, NULL, NULL, NULL, 1, NULL, NULL, NULL, NULL);
INSERT INTO `ai_tts_voice` VALUES ('TTS_MinimaxStreamTTS_0002', 'TTS_MinimaxStreamTTS', '', 'female-chengshu', '', NULL, NULL, NULL, NULL, 2, NULL, NULL, NULL, NULL);
INSERT INTO `ai_tts_voice` VALUES ('TTS_MinimaxStreamTTS_0003', 'TTS_MinimaxStreamTTS', '', 'badao_shaoye', '', NULL, NULL, NULL, NULL, 3, NULL, NULL, NULL, NULL);
INSERT INTO `ai_tts_voice` VALUES ('TTS_MinimaxStreamTTS_0004', 'TTS_MinimaxStreamTTS', '', 'bingjiao_didi', '', NULL, NULL, NULL, NULL, 4, NULL, NULL, NULL, NULL);
INSERT INTO `ai_tts_voice` VALUES ('TTS_MinimaxStreamTTS_0005', 'TTS_MinimaxStreamTTS', '', 'chunzhen_xuedi', '', NULL, NULL, NULL, NULL, 5, NULL, NULL, NULL, NULL);
INSERT INTO `ai_tts_voice` VALUES ('TTS_MinimaxStreamTTS_0006', 'TTS_MinimaxStreamTTS', '', 'lengdan_xiongzhang', '', NULL, NULL, NULL, NULL, 6, NULL, NULL, NULL, NULL);
INSERT INTO `ai_tts_voice` VALUES ('TTS_MinimaxStreamTTS_0007', 'TTS_MinimaxStreamTTS', '', 'tianxin_xiaoling', '', NULL, NULL, NULL, NULL, 7, NULL, NULL, NULL, NULL);
INSERT INTO `ai_tts_voice` VALUES ('TTS_MinimaxStreamTTS_0008', 'TTS_MinimaxStreamTTS', '', 'qiaopi_mengmei', '', NULL, NULL, NULL, NULL, 8, NULL, NULL, NULL, NULL);
INSERT INTO `ai_tts_voice` VALUES ('TTS_MinimaxStreamTTS_0009', 'TTS_MinimaxStreamTTS', '', 'wumei_yujie', '', NULL, NULL, NULL, NULL, 9, NULL, NULL, NULL, NULL);
INSERT INTO `ai_tts_voice` VALUES ('TTS_MinimaxStreamTTS_0010', 'TTS_MinimaxStreamTTS', '', 'diadia_xuemei', '', NULL, NULL, NULL, NULL, 7, NULL, NULL, NULL, NULL);
INSERT INTO `ai_tts_voice` VALUES ('TTS_MinimaxStreamTTS_0011', 'TTS_MinimaxStreamTTS', '', 'danya_xuejie', '', NULL, NULL, NULL, NULL, 8, NULL, NULL, NULL, NULL);
INSERT INTO `ai_tts_voice` VALUES ('TTS_MinimaxStreamTTS_0012', 'TTS_MinimaxStreamTTS', 'Santa Claus', 'Santa_Claus', '', NULL, NULL, NULL, NULL, 9, NULL, NULL, NULL, NULL);
INSERT INTO `ai_tts_voice` VALUES ('TTS_MinimaxStreamTTS_0013', 'TTS_MinimaxStreamTTS', 'Grinch', 'Grinch', '', NULL, NULL, NULL, NULL, 10, NULL, NULL, NULL, NULL);
