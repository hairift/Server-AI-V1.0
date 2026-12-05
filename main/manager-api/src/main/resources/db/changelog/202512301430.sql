-- ParaformerPengenalan Suara (ASR)Konfigurasi
delete from `ai_model_provider` where id = 'SYSTEM_ASR_AliyunBLStream';
INSERT INTO `ai_model_provider` (`id`, `model_type`, `provider_code`, `name`, `fields`, `sort`, `creator`, `create_date`, `updater`, `update_date`) VALUES
('SYSTEM_ASR_AliyunBLStream', 'ASR', 'aliyunbl_stream', 'ParaformerPengenalan Suara (ASR)', '[{"key":"api_key","label":"APIKunci API","type":"password"},{"key":"model","label":"Nama","type":"string"},{"key":"format","label":"AudioFormat","type":"string"},{"key":"sample_rate","label":"","type":"number"},{"key":"output_dir","label":"Direktori","type":"string"}]', 18, 1, NOW(), 1, NOW());

delete from `ai_model_config` where id = 'ASR_AliyunBLStream';
INSERT INTO `ai_model_config` VALUES ('ASR_AliyunBLStream', 'ASR', 'AliyunBLStream', 'ParaformerPengenalan Suara (ASR)', 0, 1, '{"type": "aliyunbl_stream", "api_key": "", "model": "paraformer-realtime-v2", "format": "pcm", "sample_rate": 16000, "disfluency_removal_enabled": false, "semantic_punctuation_enabled": false, "max_sentence_silence": 200, "multi_threshold_mode_enabled": false, "punctuation_prediction_enabled": true, "inverse_text_normalization_enabled": true, "output_dir": "tmp/"}', 'https://help.aliyun.com/zh/model-studio/websocket-for-paraformer-real-time-service', 'Bahasa, , ', 21, NULL, NULL, NULL, NULL);

-- PerbaruiParaformerKonfigurasi ModelDokumen
UPDATE `ai_model_config` SET
`doc_link` = 'https://help.aliyun.com/zh/model-studio/websocket-for-paraformer-real-time-service',
`remark` = 'ParaformerPengenalan Suara (ASR)Konfigurasi: 
1. Masuk https://bailian.console.aliyun.com/
2. BuatAPI-KEY https://bailian.console.aliyun.com/#/api-key
3. : paraformer-realtime-v2(), paraformer-realtime-8k-v2, paraformer-realtime-v1, paraformer-realtime-8k-v1
4. : 
 - Bahasa(, , , , , , )
 - (vocabulary_idParameter), Silakan : https://help.aliyun.com/zh/model-studio/custom-hot-words?
 - /VAD(semantic_punctuation_enabledParameter)
 - , ITN, 
5. Parameter: 
 - model: Nama, paraformer-realtime-v2
 - sample_rate: (Hz), v2, v116000, 8k8000
 - semantic_punctuation_enabled: falseVAD(), true()
 - max_sentence_silence: VAD(200-6000ms)
' WHERE `id` = 'ASR_AliyunBLStream';


-- PerbaruiASRPenyedia, Konfigurasi
delete from `ai_model_provider` where id = 'SYSTEM_ASR_DoubaoStreamASR';
INSERT INTO `ai_model_provider` (`id`, `model_type`, `provider_code`, `name`, `fields`, `sort`, `creator`, `create_date`, `updater`, `update_date`) VALUES
('SYSTEM_ASR_DoubaoStreamASR', 'ASR', 'doubao_stream', 'Pengenalan Suara (ASR)()', '[{"key":"appid","label":"ID","type":"string"},{"key":"access_token","label":"Token","type":"string"},{"key":"cluster","label":"","type":"string"},{"key":"boosting_table_name","label":"BerkasNama","type":"string"},{"key":"correct_table_name","label":"BerkasNama","type":"string"},{"key":"output_dir","label":"Direktori","type":"string"},{"key":"end_window_size","label":"(ms)","type":"number"},{"key":"enable_multilingual","label":"Aktifkan","type":"boolean"},{"key":"language","label":"Bahasa","type":"string"}]', 3, 1, NOW(), 1, NOW());
UPDATE `ai_model_config` SET 
`remark` = 'ASRKonfigurasi: 
1. ASR()ASR: ASR, ()ASR
2. , ()ASRLLM, 
3. BuatAmbilappidaccess_token
4. Pengenalan Suara (ASR)
5. Koneksi
6. BerkasSimpantmp/Direktori
Silakan : 
1. https://console.volcengine.com/speech/app
2. Buat
3. Ambilappidaccess_token
4. File Konfigurasi
, Silakan : https://www.volcengine.com/docs/6561/155738
Aktifkan, Silakan language, , , , , , . Silakan : https://www.volcengine.com/docs/6561/1354869
' WHERE `id` = 'ASR_DoubaoStreamASR';

-- PerbaruiASRKonfigurasi Model, enable_multilingualDefault
UPDATE `ai_model_config` SET
`config_json` = JSON_SET(
    `config_json`, 
    '$.enable_multilingual', false,
    '$.language', 'zh-CN'
)
WHERE `id` = 'ASR_DoubaoStreamASR' 
AND JSON_EXTRACT(`config_json`, '$.enable_multilingual') IS NULL 
AND JSON_EXTRACT(`config_json`, '$.language') IS NULL;


-- PerbaruiHuoshanDoubleStreamTTSPenyediaKonfigurasi, SuaraParameter
UPDATE `ai_model_provider`
SET `fields` = '[{"key": "ws_url", "type": "string", "label": "WebSocketAlamat"}, {"key": "appid", "type": "string", "label": "ID"}, {"key": "access_token", "type": "string", "label": "Token"}, {"key": "resource_id", "type": "string", "label": "ID"}, {"key": "speaker", "type": "string", "label": "DefaultSuara"}, {"key": "enable_ws_reuse", "type": "boolean", "label": "Aktifkan", "default": true}, {"key": "speech_rate", "type": "number", "label": "(-50~100)"}, {"key": "loudness_rate", "type": "number", "label": "(-50~100)"}, {"key": "pitch", "type": "number", "label": "(-12~12)"}, {"key": "emotion_scale", "type": "number", "label": "(1-5)"}, {"key": "emotion", "type": "string", "label": "Tipe"}]'
WHERE `id` = 'SYSTEM_TTS_HSDSTTS';

-- PerbaruiDefault
UPDATE `ai_model_config` SET
`config_json` = JSON_SET(
    `config_json`,
    '$.emotion', 'neutral',
    '$.emotion_scale', 4
)
WHERE `id` = 'TTS_HuoshanDoubleStreamTTS'
AND JSON_EXTRACT(`config_json`, '$.emotion') IS NULL 
AND JSON_EXTRACT(`config_json`, '$.emotion_scale') IS NULL;

-- DokumenCatatan
UPDATE `ai_model_config` SET 
`doc_link` = 'https://console.volcengine.com/speech/service/10007',
`remark` = 'Sintesis Suara (TTS)Konfigurasi: 
1. https://www.volcengine.com/ Daftar
2. https://console.volcengine.com/speech/service/10007 Sintesis Suara (TTS)LLM, Suara
3. Ambilappidaccess_token
5. ID: volc.service_type.10029(LLMSintesis Suara (TTS))
6. : AktifkanWebSocketKoneksi, Defaulttrue(: PerangkatStatus)
7. : -50~100, , Default0, -50~100
8. : -50~100, , Default0, -50~100
9. : -12~12, , Default0, -12~12
10. Parameter(Suara): 
 SuaraDaftar: https://www.volcengine.com/docs/6561/1257544
 - emotion_scale: , : 1~5, Default4
 - emotion: Tipe, : neutral, happy, sad, angry, fearful, disgusted, surprised
' WHERE `id` = 'TTS_HuoshanDoubleStreamTTS';
