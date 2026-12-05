-- Hapusprovider_codelinkeraiKonfigurasi
DELETE FROM `ai_model_provider` WHERE `provider_code` = 'linkerai';

-- Hapusmodel_codeLinkeraiTTSKonfigurasi Model
DELETE FROM `ai_model_config` WHERE `model_code` = 'LinkeraiTTS';

-- HapusLinkeraiTTSTTSSuara
DELETE FROM `ai_tts_voice` WHERE `tts_model_id` = 'TTS_LinkeraiTTS';
