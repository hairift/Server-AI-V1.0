-- Hapusmodel_codeGizwitsTTSKonfigurasi
DELETE FROM `ai_model_config` WHERE `model_code` = 'GizwitsTTS';

-- HapusTTSSuara
DELETE FROM `ai_tts_voice` WHERE `tts_model_id` = 'TTS_GizwitsTTS';
DELETE FROM `ai_tts_voice` WHERE `tts_model_id` = 'TTS_ACGNTTS';
