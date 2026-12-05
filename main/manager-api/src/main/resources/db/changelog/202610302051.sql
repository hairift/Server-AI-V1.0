-- PaddleSpeechTTS: Konsol Web MrGreat websocket( mrgreat-server )

UPDATE `ai_model_provider`
SET `fields` = JSON_ARRAY(
 JSON_OBJECT('key', 'protocol', 'label', 'Tipe', 'type', 'string', 'options', JSON_ARRAY('websocket')),
 JSON_OBJECT('key', 'url', 'label', 'Alamat', 'type', 'string'),
 JSON_OBJECT('key', 'spk_id', 'label', 'Suara', 'type', 'int'),
 JSON_OBJECT('key', 'sample_rate', 'label', '', 'type', 'float'),
 JSON_OBJECT('key', 'speed', 'label', '', 'type', 'float'),
 JSON_OBJECT('key', 'volume', 'label', '', 'type', 'float'),
 JSON_OBJECT('key', 'save_path', 'label', 'SimpanPath', 'type', 'string')
)
WHERE `id` = 'SYSTEM_TTS_PaddleSpeechTTS';

UPDATE `ai_model_config`
SET `remark` = 'PaddleSpeechTTS Konfigurasi: 
1. PaddleSpeech Sintesis Suara (TTS), . paddlepaddleAlamat: https://www.paddlepaddle.org.cn/
2. WebSocket (Dokumen: https://github.com/xinnan-tech/mrgreat-server/blob/main/docs/paddlespeech-deploy.md). 
3. paddlespeech , Default ws://127.0.0.1:8092/paddlespeech/tts/streaming
4. , , . 
'
WHERE `id` = 'TTS_PaddleSpeechTTS';
