-- HapusMiniMax TTSKonfigurasi, 

-- HapusMiniMax TTSKonfigurasi Model
DELETE FROM `ai_model_config` WHERE `id` = 'TTS_MinimaxTTS';

-- HapusMiniMax TTSPenyediaKonfigurasi 
DELETE FROM `ai_model_provider` WHERE `id` = 'SYSTEM_TTS_minimax';

-- HapusMiniMax TTSSuaraKonfigurasi
DELETE FROM `ai_tts_voice` WHERE `tts_model_id` = 'TTS_MinimaxTTS';
