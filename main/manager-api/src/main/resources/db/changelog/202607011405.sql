-- Add language configuration for local FunASR ASR.
UPDATE `ai_model_provider`
SET `fields` = '[{"key":"model_dir","label":"Direktori","type":"string"},{"key":"output_dir","label":"Direktori","type":"string"},{"key":"language","label":"Bahasa","type":"string","default":"auto"}]'
WHERE `id` = 'SYSTEM_ASR_FunASR';

UPDATE `ai_model_config`
SET `config_json` = JSON_SET(`config_json`, '$.language', 'auto')
WHERE `id` = 'ASR_FunASR'
AND JSON_EXTRACT(`config_json`, '$.language') IS NULL;

-- Update the FunASR local model configuration description to mention the language option.
UPDATE `ai_model_config`
SET `remark` = 'FunASRKonfigurasi Model: 
1. UnduhBerkasmrgreat-server/models/SenseVoiceSmallDirektori
2. Pengenalan Suara (ASR)
3. , Koneksi
4. BerkasSimpantmp/Direktori
5. "Bahasa": auto = ; zh(en=, ja=, ko=, yue=). '
WHERE `id` = 'ASR_FunASR';
