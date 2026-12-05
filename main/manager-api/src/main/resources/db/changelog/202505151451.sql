-- UbahTTSPermintaan
update `ai_model_provider` set `fields` =
'[{"key":"url","label":"Alamat","type":"string"},{"key":"method","label":"Permintaan","type":"string"},{"key":"params","label":"PermintaanParameter","type":"dict","dict_name":"params"},{"key":"headers","label":"Permintaan","type":"dict","dict_name":"headers"},{"key":"format","label":"AudioFormat","type":"string"},{"key":"output_dir","label":"Direktori","type":"string"}]'
where `id` = 'SYSTEM_TTS_custom';

-- UbahTTSKonfigurasi
UPDATE `ai_model_config` SET
`doc_link` = NULL,
`remark` = 'TTSKonfigurasi: 
1. TTS, PermintaanParameter, TTS
2. KokoroTTS
3. cpu: docker run -p 8880:8880 ghcr.io/remsky/kokoro-fastapi-cpu:latest
4. gpu: docker run --gpus all -p 8880:8880 ghcr.io/remsky/kokoro-fastapi-gpu:latest
Konfigurasi: 
1. paramsKonfigurasiPermintaanParameter,JSONFormat
 KokoroTTS: { "input": "{prompt_text}", "speed": 1, "voice": "zm_yunxi", "stream": true, "download_format": "mp3", "response_format": "mp3", "return_download_link": true }
2. headersKonfigurasiPermintaan
3. AudioFormat' WHERE `id` = 'TTS_CustomTTS';