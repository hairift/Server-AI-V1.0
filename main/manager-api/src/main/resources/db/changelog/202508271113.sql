-- VOSK ASRPenyedia
delete from `ai_model_provider` where id = 'SYSTEM_ASR_VoskASR';
INSERT INTO `ai_model_provider` (`id`, `model_type`, `provider_code`, `name`, `fields`, `sort`, `creator`, `create_date`, `updater`, `update_date`) VALUES
('SYSTEM_ASR_VoskASR', 'ASR', 'vosk', 'VOSKPengenalan Suara (ASR)', '[{"key": "model_path", "type": "string", "label": "Path"}, {"key": "output_dir", "type": "string", "label": "Direktori"}]', 11, 1, NOW(), 1, NOW());

-- VOSK ASRKonfigurasi Model
delete from `ai_model_config` where id = 'ASR_VoskASR';
INSERT INTO `ai_model_config` VALUES ('ASR_VoskASR', 'ASR', 'VoskASR', 'VOSKPengenalan Suara (ASR)', 0, 1, '{\"type\": \"vosk\", \"model_path\": \"\", \"output_dir\": \"tmp/\"}', NULL, NULL, 11, NULL, NULL, NULL, NULL);

-- PerbaruiVOSK ASRKonfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = 'https://alphacephei.com/vosk/',
`remark` = 'VOSK ASRKonfigurasi: 
1. VOSKPengenalan Suara (ASR), Bahasa
2. UnduhBerkas: https://alphacephei.com/vosk/models
3. vosk-model-small-cn-0.22vosk-model-cn-0.22
4. , Koneksi
5. BerkasSimpantmp/Direktori
: 
1. https://alphacephei.com/vosk/models Unduh
2. BerkasDirektorimodels/vosk/Berkas
3. KonfigurasiPath
4. : VOSK, 
' WHERE `id` = 'ASR_VoskASR';