-- PerbaruiHuoshanDoubleStreamTTSPenyediaKonfigurasi, Aktifkan
UPDATE `ai_model_provider`
SET fields = '[{"key": "ws_url", "type": "string", "label": "WebSocketAlamat"}, {"key": "appid", "type": "string", "label": "ID"}, {"key": "access_token", "type": "string", "label": "Token"}, {"key": "resource_id", "type": "string", "label": "ID"}, {"key": "speaker", "type": "string", "label": "DefaultSuara"}, {"key": "enable_ws_reuse", "type": "boolean", "label": "Aktifkan", "default": true}, {"key": "speech_rate", "type": "number", "label": "(-50~100)"}, {"key": "loudness_rate", "type": "number", "label": "(-50~100)"}, {"key": "pitch", "type": "number", "label": "(-12~12)"}]'
WHERE id = 'SYSTEM_TTS_HSDSTTS';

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
10. File Konfigurasi' WHERE `id` = 'TTS_HuoshanDoubleStreamTTS';