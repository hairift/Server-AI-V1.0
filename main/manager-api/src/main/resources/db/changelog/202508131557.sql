-- paddle_speech TTS Penyedia
DELETE FROM `ai_model_provider` WHERE id = 'SYSTEM_TTS_PaddleSpeechTTS';
INSERT INTO `ai_model_provider` (`id`, `model_type`, `provider_code`, `name`, `fields`, `sort`, `creator`, `create_date`, `updater`, `update_date`) 
VALUES ('SYSTEM_TTS_PaddleSpeechTTS', 'TTS', 'paddle_speech', 'PaddleSpeechTTS', 
'[{"key":"protocol","label":"Tipe","type":"string","options":["websocket","http"]},{"key":"url","label":"Alamat","type":"string"},{"key":"spk_id","label":"Suara","type":"int"},{"key":"sample_rate","label":"","type":"float"},{"key":"speed","label":"","type":"float"},{"key":"volume","label":"","type":"float"},{"key":"save_path","label":"SimpanPath","type":"string"}]', 
17, 1, NOW(), 1, NOW());

-- paddle_speech TTS Konfigurasi Model
DELETE FROM `ai_model_config` WHERE id = 'TTS_PaddleSpeechTTS';
INSERT INTO `ai_model_config` VALUES ('TTS_PaddleSpeechTTS', 'TTS', 'PaddleSpeechTTS', 'PaddleSpeechTTS', 0, 1, 
'{"type": "paddle_speech", "protocol": "websocket", "url": "ws://127.0.0.1:8092/paddlespeech/tts/streaming", "spk_id": "0", "sample_rate": 24000, "speed": 1.0, "volume": 1.0, "save_path": "./streaming_tts.wav"}', 
NULL, NULL, 20, NULL, NULL, NULL, NULL);

-- Perbarui PaddleSpeechTTS Konfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = 'https://github.com/PaddlePaddle/PaddleSpeech',
`remark` = 'PaddleSpeechTTS Konfigurasi: 
1. PaddleSpeech Sintesis Suara (TTS), . paddlepaddleAlamat: https://www.paddlepaddle.org.cn/
2. WebSocket HTTP , Default WebSocket (Dokumen: https://github.com/xinnan-tech/mrgreat-server/blob/main/docs/paddlespeech-deploy.md). 
3. paddlespeech , Default ws://127.0.0.1:8092/paddlespeech/tts/streaming
4. , , . 
' WHERE `id` = 'TTS_PaddleSpeechTTS';

-- HapusSuaraDefaultSuara
DELETE FROM `ai_tts_voice` WHERE tts_model_id = 'TTS_PaddleSpeechTTS';
INSERT INTO `ai_tts_voice` VALUES ('TTS_PaddleSpeechTTS_0000', 'TTS_PaddleSpeechTTS', 'Default', '0', '', NULL, NULL, NULL, NULL, 1, NULL, NULL, NULL, NULL);