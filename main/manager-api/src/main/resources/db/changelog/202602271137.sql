-- PerbaruiTTSPenyediaKonfigurasi, speed, volumeformatParameter
UPDATE `ai_model_provider`
SET fields = '[{"key":"appid","label":"ID","type":"string"},{"key":"secret_id","label":"Secret ID","type":"string"},{"key":"secret_key","label":"Secret Key","type":"string"},{"key":"format","label":"AudioFormat","type":"string"},{"key":"speed","label":"","type":"number"},{"key":"volume","label":"","type":"number"},{"key":"output_dir","label":"Direktori","type":"string"},{"key":"voice","label":"SuaraID","type":"string"},{"key":"region","label":"","type":"string"}]'
WHERE id = 'SYSTEM_TTS_TencentTTS';

-- PerbaruiTTSKonfigurasi Model, speedvolumeParameter, Parameter
UPDATE `ai_model_config` SET 
    `config_json` = JSON_SET(`config_json`, '$.speed', 0, '$.volume', 0),
 `remark` = 'TTSKonfigurasi: 
1. 
2. Suara, Konfigurasi101001
3. Koneksi
4. BerkasSimpantmp/Direktori
Silakan : 
1. https://console.cloud.tencent.com/cam/capi AmbilKunci API
2. https://console.cloud.tencent.com/tts/resourcebundle 
3. Buat
4. Ambilappid, secret_idsecret_key
5. File Konfigurasi
AudioParameter: 
- format: AudioFormat, pcm, wav, mp3
- speed: , -2~6, Default0
- volume: , -10~10, Default0'
WHERE `id` = 'TTS_TencentTTS';

-- PerbaruiCozeCnTTSPenyediaKonfigurasi, speedloudness_rateParameter
UPDATE `ai_model_provider`
SET fields = '[{"key":"voice","label":"Suara","type":"string"},{"key":"access_token","label":"Token","type":"string"},{"key":"speed","label":"","type":"number"},{"key":"loudness_rate","label":"","type":"number"},{"key":"output_dir","label":"Direktori","type":"string"},{"key":"response_format","label":"ResponsFormat","type":"string"}]'
WHERE id = 'SYSTEM_TTS_cozecn';

-- PerbaruiCozeCnTTSKonfigurasi Model, speedloudness_rateParameter, Parameter
UPDATE `ai_model_config` SET 
    `config_json` = JSON_SET(`config_json`, '$.speed', 1, '$.loudness_rate', 0),
 `remark` = 'CozeSintesis Suara (TTS)Konfigurasi: 
1. https://www.coze.cn/ DaftarMasuk
2. BuatAmbilaccess_token
3. SuaraID
AudioParameter: 
- response_format: AudioFormat, pcm, wav, mp3
- speed: , 0.5~2, Default1
- loudness_rate: , -50~100, Default0'
WHERE `id` = 'TTS_CozeCnTTS';
