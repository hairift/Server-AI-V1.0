-- Sintesis Suara (TTS)2.0 provider_code , ASR 2.0 

-- ==================== Sintesis Suara (TTS)2.0 ====================
-- Hapus TTS 2.0 Penyedia(Penyedia)
delete from `ai_model_provider` where id = 'SYSTEM_TTS_HSDSTTS_V2';

-- ==================== Pengenalan Suara (ASR)() ====================
-- Pengenalan Suara (ASR)()Penyedia, cluster, resource_id
UPDATE `ai_model_provider` SET `fields` = '[{"key":"appid","type":"string","label":"ID"},{"key":"access_token","type":"string","label":"Token"},{"key":"boosting_table_name","type":"string","label":"BerkasNama"},{"key":"correct_table_name","type":"string","label":"BerkasNama"},{"key":"output_dir","type":"string","label":"Direktori"},{"key":"end_window_size","type":"number","label":"(ms)"},{"key":"enable_multilingual","type":"boolean","label":"Aktifkan"},{"key":"language","type":"string","label":"Bahasa"},{"key":"resource_id","type":"string","label":"ID"}]' WHERE `id` = 'SYSTEM_ASR_DoubaoStreamASR';

-- Pengenalan Suara (ASR)()Konfigurasi, cluster, resource_idDefault
UPDATE `ai_model_config` SET `config_json` = JSON_REMOVE(JSON_SET(`config_json`, '$.resource_id', 'volc.bigasr.sauc.duration'), '$.cluster') WHERE `id` = 'ASR_DoubaoStreamASR';

-- ==================== Pengenalan Suara (ASR)2.0 ====================

-- Pengenalan Suara (ASR)2.0Konfigurasi
delete from `ai_model_config` where id = 'ASR_DoubaoStreamASRV2';
INSERT INTO `ai_model_config` VALUES ('ASR_DoubaoStreamASRV2', 'ASR', 'DoubaoStreamASRV2', 'Pengenalan Suara (ASR)2.0', 0, 1, '{
  "type": "doubao_stream",
  "appid": "",
  "access_token": "",
  "resource_id": "volc.seedasr.sauc.duration",
  "end_window_size": 200,
  "enable_multilingual": false,
  "language": "zh-CN",
  "output_dir": "tmp/"
}', NULL, NULL, 6, NULL, NULL, NULL, NULL);

-- Pengenalan Suara (ASR)2.0KonfigurasiDokumen
UPDATE `ai_model_config` SET
`doc_link` = 'https://www.volcengine.com/docs/6561/109979',
`remark` = 'Pengenalan Suara (ASR)2.0Konfigurasi(seed-asr): 
1. https://www.volcengine.com/ Daftar
2. https://console.volcengine.com/speech/service/10038 Pengenalan Suara (ASR)2.0
3. Ambilappidaccess_token
4. ID: (volc.seedasr.sauc.duration)(volc.seedasr.sauc.concurrent)
 - : : volc.seedasr.sauc.duration(Pengenalan Suara (ASR)2.0)
 - : : volc.seedasr.sauc.concurrent(Pengenalan Suara (ASR)2.0)

ParameterDokumen: https://www.volcengine.com/docs/6561/109979

: 
- Pengenalan Suara (ASR)2.0volc.seedasr.sauc.durationID, Pengenalan Suara (ASR)()(volc.bigasr.sauc.duration)
- Pengenalan Suara (ASR)2.0, ID
' WHERE `id` = 'ASR_DoubaoStreamASRV2';
