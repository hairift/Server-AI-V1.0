-- PerbaruiHuoshanDoubleStreamTTSPenyediaKonfigurasi, ParameterJSONKamusKonfigurasi
-- speech_rate, loudness_rate, pitch, emotion, emotion_scale Parameter audio_params, additions, mix_speaker JSONKamus

UPDATE `ai_model_provider`
SET `fields` = '[
 {"key": "ws_url", "type": "string", "label": "WebSocketAlamat"},
 {"key": "appid", "type": "string", "label": "ID"},
 {"key": "access_token", "type": "string", "label": "Token"},
 {"key": "resource_id", "type": "string", "label": "ID"},
 {"key": "speaker", "type": "string", "label": "DefaultSuara"},
 {"key": "enable_ws_reuse", "type": "boolean", "label": "Aktifkan", "default": true},
 {"key": "audio_params", "type": "dict", "label": "AudioKonfigurasi"},
 {"key": "additions", "type": "dict", "label": "TeksProsesKonfigurasi"},
 {"key": "mix_speaker", "type": "dict", "label": "Konfigurasi"}
]'
WHERE `id` = 'SYSTEM_TTS_HSDSTTS';

-- PerbaruiKonfigurasi, ParameterJSONKamus
UPDATE `ai_model_config`
SET `config_json` = JSON_SET(
    `config_json`,
    '$.audio_params', JSON_OBJECT(
        'speech_rate', CAST(COALESCE(NULLIF(JSON_UNQUOTE(JSON_EXTRACT(`config_json`, '$.speech_rate')), ''), '0') AS SIGNED),
        'loudness_rate', CAST(COALESCE(NULLIF(JSON_UNQUOTE(JSON_EXTRACT(`config_json`, '$.loudness_rate')), ''), '0') AS SIGNED)
    ),
    '$.additions', JSON_OBJECT(
        'aigc_metadata', JSON_OBJECT(),
        'cache_config', JSON_OBJECT(),
        'post_process', JSON_OBJECT(
            'pitch', CAST(COALESCE(NULLIF(JSON_UNQUOTE(JSON_EXTRACT(`config_json`, '$.pitch')), ''), '0') AS SIGNED)
        )
    ),
    '$.mix_speaker', JSON_OBJECT()
)
WHERE `id` = 'TTS_HuoshanDoubleStreamTTS';

-- HapusParameter
UPDATE `ai_model_config`
SET `config_json` = JSON_REMOVE(
    `config_json`,
    '$.speech_rate',
    '$.loudness_rate',
    '$.pitch',
    '$.emotion',
    '$.emotion_scale'
)
WHERE `id` = 'TTS_HuoshanDoubleStreamTTS';

-- PerbaruiDokumenCatatan
UPDATE `ai_model_config` SET
`doc_link` = 'https://www.volcengine.com/docs/6561/1329505',
`remark` = 'TTSKonfigurasi: 
1. https://www.volcengine.com/ Daftar
2. https://console.volcengine.com/speech/service/10007 Sintesis Suara (TTS)LLM, Suara
3. Ambilappidaccess_token
4. ID: volc.service_type.10029(LLMSintesis Suara (TTS))
5. : AktifkanWebSocketKoneksi, Defaulttrue(: PerangkatStatus)

ParameterDokumen: https://www.volcengine.com/docs/6561/1329505
[audio_params]AudioKonfigurasi - PenggunaAudioParameter
 - speech_rate: (-50~100), Default0
 - loudness_rate: (-50~100), Default0
 - emotion: Tipe(Suara), : neutral, happy, sad, angry, fearful, disgusted, surprised
 - emotion_scale: (1~5), Default4
 : {"speech_rate": 10, "loudness_rate": 5, "emotion": "happy", "emotion_scale": 4}

[additions]TeksProsesKonfigurasi - PenggunaParameter
 - post_process.pitch: (-12~12), Default0
 - aigc_metadata: AIGCDataKonfigurasi
 - cache_config: CacheKonfigurasi
 : {"post_process": {"pitch": 2}, "aigc_metadata": {}, "cache_config": {}}

[mix_speaker]Konfigurasi - Suara( TTS 1.0)
 : 
    {"speakers": [
      {"source_speaker": "zh_male_bvlazysheep","mix_factor": 0.3}, 
      {"source_speaker": "BV120_streaming","mix_factor": 0.3}, 
      {"source_speaker": "zh_male_ahu_conversation_wvae_bigtts","mix_factor": 0.4}
    ]}

: 
- SuaraParameter(emotion, emotion_scale)Suara
- SuaraDaftar: https://www.volcengine.com/docs/6561/1257544
- PenggunaAPIDokumenParameter
- Sintesis Suara (TTS)1.0Suara, req_params.speakercustom_mix_bigtts
'
WHERE `id` = 'TTS_HuoshanDoubleStreamTTS';
