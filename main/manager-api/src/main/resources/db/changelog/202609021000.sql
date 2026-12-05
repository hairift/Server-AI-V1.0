-- TTS WebSocket Alamat

UPDATE `ai_model_provider`
SET `fields` = JSON_ARRAY(
 JSON_OBJECT('key', 'api_key', 'type', 'string', 'label', 'APIKunci API'),
    JSON_OBJECT(
        'key', 'ws_url',
        'type', 'string',
 'label', 'WebSocketAlamat(Workspace ID)',
        'default', 'wss://dashscope.aliyuncs.com/api-ws/v1/inference/'
    ),
 JSON_OBJECT('key', 'output_dir', 'type', 'string', 'label', 'Direktori'),
 JSON_OBJECT('key', 'model', 'type', 'string', 'label', ''),
 JSON_OBJECT('key', 'voice', 'type', 'string', 'label', 'Suara'),
 JSON_OBJECT('key', 'format', 'type', 'string', 'label', 'AudioFormat'),
 JSON_OBJECT('key', 'sample_rate', 'type', 'number', 'label', ''),
 JSON_OBJECT('key', 'volume', 'type', 'number', 'label', ''),
 JSON_OBJECT('key', 'rate', 'type', 'number', 'label', ''),
 JSON_OBJECT('key', 'pitch', 'type', 'number', 'label', '')
)
WHERE `id` = 'SYSTEM_TTS_AliBLStreamTTS';

UPDATE `ai_model_config`
SET `config_json` = JSON_SET(
    `config_json`,
    '$.ws_url',
    COALESCE(
        NULLIF(JSON_UNQUOTE(JSON_EXTRACT(`config_json`, '$.ws_url')), ''),
        'wss://dashscope.aliyuncs.com/api-ws/v1/inference/'
    )
)
WHERE `id` = 'TTS_AliBLStreamTTS';

UPDATE `ai_model_config`
SET `remark` = ' TTS Konfigurasi: 
1. APIKunci API DashScope API Key
2. wss://dashscope.aliyuncs.com/api-ws/v1/inference/
3. 2() wss://<WorkspaceId>.cn-beijing.maas.aliyuncs.com/api-ws/v1/inference
4. wss://<WorkspaceId>.ap-southeast-1.maas.aliyuncs.com/api-ws/v1/inference
5. <WorkspaceId> ID; WSS Alamat
6. CosyVoice , , Konfigurasi'
WHERE `id` = 'TTS_AliBLStreamTTS';
