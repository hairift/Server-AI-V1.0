-- ============================================================================
-- MrGreat Server (Server-AI-V1.0) — Kurasi Penyedia AI Indonesia & Global
-- Pemegang Hak: Universitas Catur Insan Cendekia (UCIC)
-- Pencipta: Muhammad Arif Triyana
-- ============================================================================

-- 1. Hapus penyedia khusus Tiongkok yang tidak optimal/tidak didukung di Indonesia
DELETE FROM `ai_tts_voice` WHERE `tts_model_id` IN (
    'TTS_DoubaoTTS', 'TTS_AliyunTTS', 'TTS_TencentTTS', 'TTS_XunfeiTTS',
    'TTS_MinimaxTTS', 'TTS_HuoshanDoubleStreamTTS', 'TTS_CosyVoiceSiliconflow',
    'TTS_PaddleSpeech', 'TTS_IndexStreamTTS', 'TTS_CozeCnTTS', 'TTS_AliBLTTS'
);

DELETE FROM `ai_model_config` WHERE `model_code` IN (
    'DoubaoTTS', 'AliyunTTS', 'TencentTTS', 'XunfeiTTS', 'MinimaxTTS',
    'HuoshanDoubleStreamTTS', 'CosyVoiceSiliconflow', 'PaddleSpeech', 'IndexStreamTTS',
    'CozeCnTTS', 'AliBLTTS', 'DoubaoASR', 'AliyunASR', 'TencentASR', 'BaiduASR',
    'XunfeiASR', 'Qwen3ASR', 'ChatGLMLLM', 'AliBLLLM', 'DoubaoLLM', 'CozeLLM',
    'DeepSeekLLM', 'ChatGLMVLLM', 'QwenVLLM'
);

DELETE FROM `ai_model_provider` WHERE `provider_code` IN (
    'doubao', 'doubao_stream', 'huoshan_double_stream', 'aliyun', 'aliyun_stream',
    'aliyunbl_stream', 'alibl_stream', 'tencent', 'baidu', 'xunfei_stream',
    'minimax_httpstream', 'paddle_speech', 'index_stream', 'cozecn', 'coze',
    'siliconflow', 'qwen3_asr_flash', 'AliBL', 'dify', 'fastgpt', 'xinference'
);

-- 2. Tambahkan Penyedia LLM (Gratis, Berbayar, Offline)
DELETE FROM `ai_model_provider` WHERE `id` IN (
    'SYSTEM_LLM_pteroai', 'SYSTEM_LLM_groq', 'SYSTEM_LLM_openrouter',
    'SYSTEM_LLM_nvidianim', 'SYSTEM_LLM_gemini', 'SYSTEM_LLM_openai',
    'SYSTEM_LLM_claude', 'SYSTEM_LLM_ollama', 'SYSTEM_LLM_vllm', 'SYSTEM_LLM_lmstudio'
);

INSERT INTO `ai_model_provider` (`id`, `model_type`, `provider_code`, `name`, `fields`, `sort`, `creator`, `create_date`, `updater`, `update_date`) VALUES
('SYSTEM_LLM_pteroai', 'LLM', 'openai', 'Ptero AI [Gratis]', '[{"key":"base_url","label":"Base URL","type":"string"},{"key":"model_name","label":"Nama Model","type":"string"},{"key":"api_key","label":"API Key","type":"string"},{"key":"temperature","label":"Temperature","type":"number"},{"key":"max_tokens","label":"Max Tokens","type":"number"}]', 1, 1, NOW(), 1, NOW()),
('SYSTEM_LLM_groq', 'LLM', 'openai', 'Groq LPU [Gratis]', '[{"key":"base_url","label":"Base URL","type":"string"},{"key":"model_name","label":"Nama Model","type":"string"},{"key":"api_key","label":"API Key","type":"string"},{"key":"temperature","label":"Temperature","type":"number"},{"key":"max_tokens","label":"Max Tokens","type":"number"}]', 2, 1, NOW(), 1, NOW()),
('SYSTEM_LLM_openrouter', 'LLM', 'openai', 'OpenRouter [Gratis/Berbayar]', '[{"key":"base_url","label":"Base URL","type":"string"},{"key":"model_name","label":"Nama Model","type":"string"},{"key":"api_key","label":"API Key","type":"string"},{"key":"temperature","label":"Temperature","type":"number"},{"key":"max_tokens","label":"Max Tokens","type":"number"}]', 3, 1, NOW(), 1, NOW()),
('SYSTEM_LLM_nvidianim', 'LLM', 'openai', 'NVIDIA NIM [Gratis]', '[{"key":"base_url","label":"Base URL","type":"string"},{"key":"model_name","label":"Nama Model","type":"string"},{"key":"api_key","label":"API Key","type":"string"},{"key":"temperature","label":"Temperature","type":"number"},{"key":"max_tokens","label":"Max Tokens","type":"number"}]', 4, 1, NOW(), 1, NOW()),
('SYSTEM_LLM_gemini', 'LLM', 'gemini', 'Google Gemini [Gratis/Berbayar]', '[{"key":"model_name","label":"Nama Model","type":"string"},{"key":"api_key","label":"API Key","type":"string"}]', 5, 1, NOW(), 1, NOW()),
('SYSTEM_LLM_openai', 'LLM', 'openai', 'OpenAI GPT [Berbayar]', '[{"key":"base_url","label":"Base URL","type":"string"},{"key":"model_name","label":"Nama Model","type":"string"},{"key":"api_key","label":"API Key","type":"string"},{"key":"temperature","label":"Temperature","type":"number"},{"key":"max_tokens","label":"Max Tokens","type":"number"}]', 6, 1, NOW(), 1, NOW()),
('SYSTEM_LLM_claude', 'LLM', 'openai', 'Anthropic Claude via Gateway [Berbayar]', '[{"key":"base_url","label":"Base URL","type":"string"},{"key":"model_name","label":"Nama Model","type":"string"},{"key":"api_key","label":"API Key","type":"string"},{"key":"temperature","label":"Temperature","type":"number"},{"key":"max_tokens","label":"Max Tokens","type":"number"}]', 7, 1, NOW(), 1, NOW()),
('SYSTEM_LLM_ollama', 'LLM', 'ollama', 'Ollama [Offline]', '[{"key":"base_url","label":"Base URL","type":"string"},{"key":"model_name","label":"Nama Model","type":"string"}]', 8, 1, NOW(), 1, NOW()),
('SYSTEM_LLM_vllm', 'LLM', 'openai', 'vLLM [Offline]', '[{"key":"base_url","label":"Base URL","type":"string"},{"key":"model_name","label":"Nama Model","type":"string"},{"key":"api_key","label":"API Key","type":"string"}]', 9, 1, NOW(), 1, NOW()),
('SYSTEM_LLM_lmstudio', 'LLM', 'openai', 'LM Studio [Offline]', '[{"key":"base_url","label":"Base URL","type":"string"},{"key":"model_name","label":"Nama Model","type":"string"},{"key":"api_key","label":"API Key","type":"string"}]', 10, 1, NOW(), 1, NOW());

-- 3. Tambahkan Penyedia TTS & Voice Clone (Prioritas Indonesia & Inggris)
DELETE FROM `ai_model_provider` WHERE `id` IN (
    'SYSTEM_TTS_edge', 'SYSTEM_TTS_supertonic', 'SYSTEM_TTS_elevenlabs',
    'SYSTEM_TTS_openai', 'SYSTEM_TTS_fishspeech', 'SYSTEM_TTS_gptsovits'
);

INSERT INTO `ai_model_provider` (`id`, `model_type`, `provider_code`, `name`, `fields`, `sort`, `creator`, `create_date`, `updater`, `update_date`) VALUES
('SYSTEM_TTS_edge', 'TTS', 'edge', 'Edge TTS [Gratis]', '[{"key":"voice","label":"ID Suara","type":"string"},{"key":"output_dir","label":"Direktori Output","type":"string"}]', 1, 1, NOW(), 1, NOW()),
('SYSTEM_TTS_supertonic', 'TTS', 'supertonic', 'Supertonic TTS [Gratis/Offline]', '[{"key":"api_url","label":"API URL","type":"string"},{"key":"voice","label":"ID Suara","type":"string"},{"key":"lang","label":"Bahasa (id/en)","type":"string"},{"key":"speed","label":"Kecepatan","type":"number"},{"key":"output_dir","label":"Direktori Output","type":"string"}]', 2, 1, NOW(), 1, NOW()),
('SYSTEM_TTS_elevenlabs', 'TTS', 'elevenlabs', 'ElevenLabs TTS & Clone [Berbayar]', '[{"key":"api_key","label":"API Key","type":"string"},{"key":"model_id","label":"Model ID","type":"string"},{"key":"voice","label":"Voice ID","type":"string"},{"key":"output_dir","label":"Direktori Output","type":"string"}]', 3, 1, NOW(), 1, NOW()),
('SYSTEM_TTS_openai', 'TTS', 'openai', 'OpenAI TTS [Berbayar]', '[{"key":"api_url","label":"API URL","type":"string"},{"key":"api_key","label":"API Key","type":"string"},{"key":"model","label":"Model","type":"string"},{"key":"voice","label":"Suara","type":"string"},{"key":"output_dir","label":"Direktori Output","type":"string"}]', 4, 1, NOW(), 1, NOW()),
('SYSTEM_TTS_fishspeech', 'TTS', 'fishspeech', 'Fish Speech Voice Clone [Gratis/Offline]', '[{"key":"api_url","label":"API URL","type":"string"},{"key":"api_key","label":"API Key","type":"string"},{"key":"reference_id","label":"Reference ID","type":"string"},{"key":"output_dir","label":"Direktori Output","type":"string"}]', 5, 1, NOW(), 1, NOW()),
('SYSTEM_TTS_gptsovits', 'TTS', 'gpt_sovits_v2', 'GPT-SoVITS V2 Voice Clone [Gratis/Offline]', '[{"key":"url","label":"API URL","type":"string"},{"key":"text_lang","label":"Bahasa Teks","type":"string"},{"key":"prompt_lang","label":"Bahasa Referensi","type":"string"},{"key":"ref_audio_path","label":"Path Audio Referensi","type":"string"},{"key":"output_dir","label":"Direktori Output","type":"string"}]', 6, 1, NOW(), 1, NOW());

-- 4. Tambahkan Penyedia ASR (Indonesia & Inggris)
DELETE FROM `ai_model_provider` WHERE `id` IN (
    'SYSTEM_ASR_groq', 'SYSTEM_ASR_sherpa', 'SYSTEM_ASR_vosk',
    'SYSTEM_ASR_openai', 'SYSTEM_ASR_deepgram'
);

INSERT INTO `ai_model_provider` (`id`, `model_type`, `provider_code`, `name`, `fields`, `sort`, `creator`, `create_date`, `updater`, `update_date`) VALUES
('SYSTEM_ASR_groq', 'ASR', 'openai', 'Groq Whisper Turbo [Gratis]', '[{"key":"base_url","label":"Base URL","type":"string"},{"key":"api_key","label":"API Key","type":"string"},{"key":"model_name","label":"Model","type":"string"},{"key":"language","label":"Kode Bahasa (id/en)","type":"string"},{"key":"output_dir","label":"Direktori Output","type":"string"}]', 1, 1, NOW(), 1, NOW()),
('SYSTEM_ASR_sherpa', 'ASR', 'sherpa_onnx_local', 'Sherpa-ONNX Lokal [Offline]', '[{"key":"model_dir","label":"Direktori Model","type":"string"},{"key":"output_dir","label":"Direktori Output","type":"string"}]', 2, 1, NOW(), 1, NOW()),
('SYSTEM_ASR_vosk', 'ASR', 'vosk', 'Vosk ASR [Offline]', '[{"key":"model_path","label":"Path Model","type":"string"},{"key":"output_dir","label":"Direktori Output","type":"string"}]', 3, 1, NOW(), 1, NOW()),
('SYSTEM_ASR_openai', 'ASR', 'openai', 'OpenAI Whisper [Berbayar]', '[{"key":"base_url","label":"Base URL","type":"string"},{"key":"api_key","label":"API Key","type":"string"},{"key":"model_name","label":"Model","type":"string"},{"key":"language","label":"Kode Bahasa (id/en)","type":"string"},{"key":"output_dir","label":"Direktori Output","type":"string"}]', 4, 1, NOW(), 1, NOW()),
('SYSTEM_ASR_deepgram', 'ASR', 'deepgram', 'Deepgram Nova-2 [Berbayar]', '[{"key":"base_url","label":"Base URL","type":"string"},{"key":"api_key","label":"API Key","type":"string"},{"key":"model_name","label":"Model","type":"string"},{"key":"language","label":"Kode Bahasa (id/en)","type":"string"},{"key":"output_dir","label":"Direktori Output","type":"string"}]', 5, 1, NOW(), 1, NOW());

-- 5. Konfigurasi Model Default Siap Pakai
DELETE FROM `ai_model_config` WHERE `id` IN (
    'LLM_PteroAILLM', 'LLM_GroqLLM', 'LLM_OpenRouterLLM', 'LLM_NvidiaNIMLLM',
    'LLM_GeminiLLM', 'LLM_OllamaLLM', 'TTS_EdgeTTS', 'TTS_SupertonicTTS',
    'TTS_ElevenLabsTTS', 'ASR_GroqWhisperASR'
);

INSERT INTO `ai_model_config` (`id`, `model_type`, `model_code`, `model_name`, `is_default`, `is_enabled`, `config_json`, `doc_link`, `remark`, `sort`, `creator`, `create_date`, `updater`, `update_date`) VALUES
('LLM_PteroAILLM', 'LLM', 'PteroAILLM', 'Ptero AI - Agnes 2.5 Flash [Gratis]', 1, 1, '{"type":"openai","base_url":"https://ptero.pro/wp-json/mlp/v1","model_name":"agnes-2.5-flash:agnes","api_key":"your_ptero_ai_api_key","temperature":0.7,"max_tokens":500}', 'https://ptero.pro/', 'Penyedia LLM gratis kompatibel OpenAI (endpoint wp-json/mlp/v1)', 1, 1, NOW(), 1, NOW()),
('LLM_GroqLLM', 'LLM', 'GroqLLM', 'Groq Llama 3.3 70B [Gratis]', 0, 1, '{"type":"openai","base_url":"https://api.groq.com/openai/v1","model_name":"llama-3.3-70b-versatile","api_key":"gsk_your_groq_api_key","temperature":0.7,"max_tokens":500}', 'https://console.groq.com/', 'Inferensi LLM super cepat untuk latensi rendah', 2, 1, NOW(), 1, NOW()),
('LLM_OpenRouterLLM', 'LLM', 'OpenRouterLLM', 'OpenRouter Free Router [Gratis]', 0, 1, '{"type":"openai","base_url":"https://openrouter.ai/api/v1","model_name":"openrouter/free","api_key":"sk-or-your_openrouter_api_key","temperature":0.7,"max_tokens":500}', 'https://openrouter.ai/', 'Gateway multi-model (Llama, Claude, Gemini, Nemotron)', 3, 1, NOW(), 1, NOW()),
('LLM_NvidiaNIMLLM', 'LLM', 'NvidiaNIMLLM', 'NVIDIA NIM Nemotron 3.5 Bolt [Gratis]', 0, 1, '{"type":"openai","base_url":"https://integrate.api.nvidia.com/v1","model_name":"nvidia/nemotron-3.5-bolt-e4b","api_key":"nvapi-your_nvidia_nim_key","temperature":0.7,"max_tokens":500}', 'https://build.nvidia.com/', 'API inferensi cepat gratis dari NVIDIA', 4, 1, NOW(), 1, NOW()),
('LLM_GeminiLLM', 'LLM', 'GeminiLLM', 'Google Gemini 2.0 Flash [Gratis/Berbayar]', 0, 1, '{"type":"gemini","model_name":"gemini-2.0-flash","api_key":"your_gemini_api_key"}', 'https://aistudio.google.com/', 'Model Google Gemini cepat & akurat untuk Bahasa Indonesia', 5, 1, NOW(), 1, NOW()),
('LLM_OllamaLLM', 'LLM', 'OllamaLLM', 'Ollama Lokal [Offline]', 0, 1, '{"type":"ollama","base_url":"http://127.0.0.1:11434","model_name":"qwen2.5:7b"}', 'https://ollama.com/', 'Menjalankan model LLM secara offline di komputer lokal', 6, 1, NOW(), 1, NOW()),
('ASR_GroqWhisperASR', 'ASR', 'GroqWhisperASR', 'Groq Whisper Turbo [Gratis]', 1, 1, '{"type":"openai","base_url":"https://api.groq.com/openai/v1/audio/transcriptions","api_key":"gsk_your_groq_api_key","model_name":"whisper-large-v3-turbo","language":"id","output_dir":"tmp/"}', 'https://console.groq.com/', 'Speech-to-Text super cepat untuk Bahasa Indonesia & Inggris', 1, 1, NOW(), 1, NOW()),
('TTS_EdgeTTS', 'TTS', 'EdgeTTS', 'Edge TTS [Gratis]', 1, 1, '{"type":"edge","voice":"id-ID-GadisNeural","output_dir":"tmp/"}', 'https://github.com/rany2/edge-tts', 'TTS gratis Microsoft Edge dengan suara Bahasa Indonesia natural', 1, 1, NOW(), 1, NOW()),
('TTS_SupertonicTTS', 'TTS', 'SupertonicTTS', 'Supertonic TTS [Gratis/Offline]', 0, 1, '{"type":"supertonic","api_url":"http://127.0.0.1:8080/tts","voice":"M1","lang":"id","speed":1.05,"steps":5,"format":"wav","output_dir":"tmp/"}', 'https://huggingface.co/Supertone/supertonic-3', 'TTS cepat lokal/offline', 2, 1, NOW(), 1, NOW()),
('TTS_ElevenLabsTTS', 'TTS', 'ElevenLabsTTS', 'ElevenLabs Flash v2.5 [Gratis/Berbayar]', 0, 1, '{"type":"elevenlabs","base_url":"https://api.elevenlabs.io/v1","api_key":"your_elevenlabs_api_key","model_id":"eleven_flash_v2_5","voice":"pNInz6obpgDQGcFmaJgB","format":"mp3","output_dir":"tmp/"}', 'https://elevenlabs.io/', 'TTS & Voice Clone kualitas studio berlatensi rendah', 3, 1, NOW(), 1, NOW());

-- 6. Daftar Suara TTS Bahasa Indonesia & Inggris
DELETE FROM `ai_tts_voice` WHERE `tts_model_id` = 'TTS_EdgeTTS' AND `tts_voice` LIKE 'zh-%';
DELETE FROM `ai_tts_voice` WHERE `id` IN (
    'TTS_EdgeTTS_ID_01', 'TTS_EdgeTTS_ID_02', 'TTS_EdgeTTS_EN_01', 'TTS_EdgeTTS_EN_02',
    'TTS_Supertonic_01', 'TTS_Supertonic_02', 'TTS_ElevenLabs_01', 'TTS_ElevenLabs_02', 'TTS_OpenAI_01'
);

INSERT INTO `ai_tts_voice` (`id`, `tts_model_id`, `name`, `tts_voice`, `languages`, `voice_demo`, `remark`, `sort`, `creator`, `create_date`, `updater`, `update_date`) VALUES
('TTS_EdgeTTS_ID_01', 'TTS_EdgeTTS', 'Gadis (Indonesia) [Gratis]', 'id-ID-GadisNeural', 'Bahasa Indonesia', '/audio/voices/id-ID-GadisNeural.mp3', 'Suara wanita natural Bahasa Indonesia', 1, 1, NOW(), 1, NOW()),
('TTS_EdgeTTS_ID_02', 'TTS_EdgeTTS', 'Ardi (Indonesia) [Gratis]', 'id-ID-ArdiNeural', 'Bahasa Indonesia', '/audio/voices/id-ID-ArdiNeural.mp3', 'Suara pria natural Bahasa Indonesia', 2, 1, NOW(), 1, NOW()),
('TTS_EdgeTTS_EN_01', 'TTS_EdgeTTS', 'Jenny (English US) [Gratis]', 'en-US-JennyNeural', 'English', '/audio/voices/en-US-JennyNeural.mp3', 'Natural US English female voice', 3, 1, NOW(), 1, NOW()),
('TTS_EdgeTTS_EN_02', 'TTS_EdgeTTS', 'Guy (English US) [Gratis]', 'en-US-GuyNeural', 'English', '/audio/voices/en-US-GuyNeural.mp3', 'Natural US English male voice', 4, 1, NOW(), 1, NOW()),
('TTS_Supertonic_01', 'TTS_SupertonicTTS', 'Supertonic M1 [Gratis]', 'M1', 'Indonesia / English', '/audio/voices/id-ID-ArdiNeural.mp3', 'Suara pria cepat Supertonic', 1, 1, NOW(), 1, NOW()),
('TTS_Supertonic_02', 'TTS_SupertonicTTS', 'Supertonic F1 [Gratis]', 'F1', 'Indonesia / English', '/audio/voices/id-ID-GadisNeural.mp3', 'Suara wanita cepat Supertonic', 2, 1, NOW(), 1, NOW()),
('TTS_ElevenLabs_01', 'TTS_ElevenLabsTTS', 'Adam (ElevenLabs) [Gratis/Free Tier]', 'pNInz6obpgDQGcFmaJgB', 'Indonesia / English', '/audio/voices/elevenlabs-adam.mp3', 'ElevenLabs Flash v2.5 narator pria', 1, 1, NOW(), 1, NOW()),
('TTS_ElevenLabs_02', 'TTS_ElevenLabsTTS', 'Sarah (ElevenLabs) [Gratis/Free Tier]', 'EXAVITQu4vr4xnSDxMaL', 'Indonesia / English', '/audio/voices/elevenlabs-sarah.mp3', 'ElevenLabs Flash v2.5 wanita ramah', 2, 1, NOW(), 1, NOW()),
('TTS_ElevenLabs_03', 'TTS_ElevenLabsTTS', 'Antoni (ElevenLabs) [Gratis/Free Tier]', 'ErXwobaYiN019PkySvjV', 'Indonesia / English', '/audio/voices/elevenlabs-antoni.mp3', 'ElevenLabs Flash v2.5 pria natural', 3, 1, NOW(), 1, NOW()),
('TTS_ElevenLabs_04', 'TTS_ElevenLabsTTS', 'Lily (ElevenLabs) [Gratis/Free Tier]', 'pFZP5JQG7iQjIQuC4Bku', 'Indonesia / English', '/audio/voices/elevenlabs-lily.mp3', 'ElevenLabs Flash v2.5 wanita ekspresif', 4, 1, NOW(), 1, NOW()),
('TTS_OpenAI_01', 'TTS_OpenAITTS', 'Nova (OpenAI) [Berbayar]', 'nova', 'Indonesia / English', '/audio/voices/en-US-JennyNeural.mp3', 'OpenAI TTS-1 natural', 1, 1, NOW(), 1, NOW());

-- 7. Perbarui Template Agen Default ke MrGreat UCIC (Bahasa Indonesia)
UPDATE `ai_agent_template`
SET `agent_name` = 'MrGreat (Asisten Kampus UCIC)',
    `system_prompt` = 'Kamu adalah MrGreat, asisten AI suara pintar dari Universitas Catur Insan Cendekia (UCIC), Cirebon, yang dikembangkan oleh Muhammad Arif Triyana (Teknik Informatika UCIC). Jawab dengan ramah, ringkas, akurat, dan bebas halusinasi.',
    `lang_code` = 'id',
    `language` = 'Bahasa Indonesia',
    `llm_model_id` = 'LLM_PteroAILLM',
    `asr_model_id` = 'ASR_GroqWhisperASR',
    `tts_model_id` = 'TTS_EdgeTTS',
    `tts_voice_id` = 'TTS_EdgeTTS_ID_01'
WHERE `sort` = 1 OR `id` = '1';
