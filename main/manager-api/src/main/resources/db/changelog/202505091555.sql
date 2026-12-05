-- PerbaruiPenyedia
UPDATE `ai_model_provider` SET fields = '[{"key": "host", "type": "string", "label": "Alamat"}, {"key": "port", "type": "number", "label": "Port"}, {"key": "type", "type": "string", "label": "Tipe"}, {"key": "is_ssl", "type": "boolean", "label": "SSL"}, {"key": "api_key", "type": "string", "label": "APIKunci API"}, {"key": "output_dir", "type": "string", "label": "Direktori"}]' WHERE id = 'SYSTEM_ASR_FunASRServer';

-- PerbaruiKonfigurasi Model
UPDATE `ai_model_config` SET 
config_json = '{"host": "127.0.0.1", "port": 10096, "type": "fun_server", "is_ssl": true, "api_key": "none", "output_dir": "tmp/"}',
`doc_link` = 'https://github.com/modelscope/FunASR/blob/main/runtime/docs/SDK_advanced_guide_online_zh.md',
`remark` = 'FunASR, FunASRAPI, 
: mkdir -p ./funasr-runtime-resources/models
: sudo docker run -p 10096:10095 -it --privileged=true -v $PWD/funasr-runtime-resources/models:/workspace/models registry.cn-hangzhou.aliyuncs.com/funasr_repo/funasr:funasr-runtime-sdk-online-cpu-0.1.12
, : cd FunASR/runtime
Keluar, : nohup bash run_server_2pass.sh --download-model-dir /workspace/models --vad-dir damo/speech_fsmn_vad_zh-cn-16k-common-onnx --model-dir damo/speech_paraformer-large-vad-punc_asr_nat-zh-cn-16k-common-vocab8404-onnx --online-model-dir damo/speech_paraformer-large_asr_nat-zh-cn-16k-common-vocab8404-online-onnx --punc-dir damo/punc_ct-transformer_zh-cn-common-vad_realtime-vocab272727-onnx --lm-dir damo/speech_ngram_lm_zh-cn-ai-wesp-fst --itn-dir thuduj12/fst_itn_zh --hotword /workspace/models/hotwords.txt > log.txt 2>&1 &
, : tail -f log.txt
, Unduh, UnduhKoneksi
CPU, GPU, : https://github.com/modelscope/FunASR/blob/main/runtime/docs/SDK_advanced_guide_online_zh.md' WHERE `id` = 'ASR_FunASRServer';

-- FishSpeechKonfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = 'https://github.com/xinnan-tech/mrgreat-server/blob/main/docs/fish-speech-integration.md',
`remark` = 'FishSpeechKonfigurasi: 
1. FishSpeech
2. Suara
3. , Koneksi
4. BerkasSimpantmp/Direktori
5. https://github.com/xinnan-tech/mrgreat-server/blob/main/docs/fish-speech-integration.md' WHERE `id` = 'TTS_FishSpeech';
