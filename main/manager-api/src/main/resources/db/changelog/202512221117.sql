-- PerbaruiASRPenyedia, end_window_sizeKonfigurasi
delete from `ai_model_provider` where id = 'SYSTEM_ASR_DoubaoStreamASR';
INSERT INTO `ai_model_provider` (`id`, `model_type`, `provider_code`, `name`, `fields`, `sort`, `creator`, `create_date`, `updater`, `update_date`) VALUES
('SYSTEM_ASR_DoubaoStreamASR', 'ASR', 'doubao_stream', 'Pengenalan Suara (ASR)()', '[{"key":"appid","label":"ID","type":"string"},{"key":"access_token","label":"Token","type":"string"},{"key":"cluster","label":"","type":"string"},{"key":"boosting_table_name","label":"BerkasNama","type":"string"},{"key":"correct_table_name","label":"BerkasNama","type":"string"},{"key":"output_dir","label":"Direktori","type":"string"},{"key":"end_window_size","label":"(ms)","type":"number"}]', 3, 1, NOW(), 1, NOW());


-- PerbaruiASRKonfigurasi Model, end_window_sizeDefault
UPDATE `ai_model_config` SET
`config_json` = JSON_SET(`config_json`, '$.end_window_size', 200)
WHERE `id` = 'ASR_DoubaoStreamASR' AND JSON_EXTRACT(`config_json`, '$.end_window_size') IS NULL;
