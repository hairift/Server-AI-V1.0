-- Index-TTS-vLLMTTSPenyedia
delete from `ai_model_provider` where id = 'SYSTEM_TTS_IndexStreamTTS';
INSERT INTO `ai_model_provider` (`id`, `model_type`, `provider_code`, `name`, `fields`, `sort`, `creator`, `create_date`, `updater`, `update_date`) VALUES
('SYSTEM_TTS_IndexStreamTTS', 'TTS', 'index_stream', 'Index-TTS-vLLMSintesis Suara (TTS)', '[{"key":"api_url","label":"APIAlamat","type":"string"},{"key":"voice","label":"DefaultSuara","type":"string"},{"key":"audio_format","label":"AudioFormat","type":"string"},{"key":"output_dir","label":"Direktori","type":"string"}]', 16, 1, NOW(), 1, NOW());

-- Index-TTS-vLLMTTSKonfigurasi Model
delete from `ai_model_config` where id = 'TTS_IndexStreamTTS';
INSERT INTO `ai_model_config` VALUES ('TTS_IndexStreamTTS', 'TTS', 'IndexStreamTTS', 'Index-TTS-vLLMSintesis Suara (TTS)', 0, 1, '{\"type\": \"index_stream\", \"api_url\": \"http://127.0.0.1:11996/tts\", \"voice\": \"jay_klee\", \"audio_format\": \"pcm\", \"output_dir\": \"tmp/\"}', NULL, NULL, 19, NULL, NULL, NULL, NULL);

-- PerbaruiIndex-TTS-vLLMTTSKonfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = 'https://github.com/Ksuriuri/index-tts-vllm',
`remark` = 'Index-TTS-vLLMTTSKonfigurasi: 
1. Index-TTS-vLLMIndex-TTSvLLM, Sintesis Suara (TTS)
2. Suara, , 
3. Index-TTS-vLLM, KonfigurasiAPIAlamat
4. , 
5. Suara, assetsBerkasDaftarSuara
: 
1. : git clone https://github.com/Ksuriuri/index-tts-vllm.git
2. : pip install -r requirements.txt
3. Mulai: python app.py
4. Default http://127.0.0.1:11996
5. Suara, assetsBerkasDaftar
6. AudioFormat: pcm, wav, mp3
Konfigurasi, Silakan : https://github.com/Ksuriuri/index-tts-vllm/blob/master/README.md
' WHERE `id` = 'TTS_IndexStreamTTS';

-- Index-TTS-vLLMTTSSuara
delete from `ai_tts_voice` where tts_model_id = 'TTS_IndexStreamTTS';
-- DefaultSuara
INSERT INTO `ai_tts_voice` VALUES ('TTS_IndexStreamTTS_0001', 'TTS_IndexStreamTTS', 'Jay Klee', 'jay_klee', '', NULL, NULL, NULL, NULL, 1, NULL, NULL, NULL, NULL);
