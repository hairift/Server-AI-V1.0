-- FunASRPengenalan Suara (ASR)PenyediaKonfigurasi
DELETE FROM `ai_model_provider` WHERE `id` = 'SYSTEM_ASR_FunASRServer';
INSERT INTO `ai_model_provider` (`id`, `model_type`, `provider_code`, `name`, `fields`, `sort`, `creator`, `create_date`, `updater`, `update_date`) VALUES
('SYSTEM_ASR_FunASRServer', 'ASR', 'fun_server', 'FunASRPengenalan Suara (ASR)', '[{"key":"host","label":"Alamat","type":"string"},{"key":"port","label":"Port","type":"number"}]', 4, 1, NOW(), 1, NOW());

DELETE FROM `ai_model_config` WHERE `id` = 'ASR_FunASRServer';
INSERT INTO `ai_model_config` VALUES ('ASR_FunASRServer', 'ASR', 'FunASRServer', 'FunASRPengenalan Suara (ASR)', 0, 1, '{\"type\": \"fun_server\", \"host\": \"127.0.0.1\", \"port\": 10096}', NULL, NULL, 5, NULL, NULL, NULL, NULL);

-- Ubahai_model_configremarkTipeTEXT
ALTER TABLE `ai_model_config` MODIFY COLUMN `remark` TEXT COMMENT 'Catatan'; 

-- PerbaruiASRKonfigurasi ModelDokumen
UPDATE `ai_model_config` SET 
`doc_link` = 'https://github.com/modelscope/FunASR/blob/main/runtime/docs/SDK_advanced_guide_online_zh.md',
`remark` = 'FunASR, FunASRAPI, 
: mkdir -p ./funasr-runtime-resources/models
: sudo docker run -d -p 10096:10095 --privileged=true -v $PWD/funasr-runtime-resources/models:/workspace/models registry.cn-hangzhou.aliyuncs.com/funasr_repo/funasr:funasr-runtime-sdk-online-cpu-0.1.12
, : cd FunASR/runtime
Keluar, : nohup bash run_server_2pass.sh --download-model-dir /workspace/models --vad-dir damo/speech_fsmn_vad_zh-cn-16k-common-onnx --model-dir damo/speech_paraformer-large-vad-punc_asr_nat-zh-cn-16k-common-vocab8404-onnx --online-model-dir damo/speech_paraformer-large_asr_nat-zh-cn-16k-common-vocab8404-online-onnx --punc-dir damo/punc_ct-transformer_zh-cn-common-vad_realtime-vocab272727-onnx --lm-dir damo/speech_ngram_lm_zh-cn-ai-wesp-fst --itn-dir thuduj12/fst_itn_zh --hotword /workspace/models/hotwords.txt > log.txt 2>&1 &
, : tail -f log.txt
, Unduh, UnduhKoneksi
CPU, GPU, : https://github.com/modelscope/FunASR/blob/main/runtime/docs/SDK_advanced_guide_online_zh.md' WHERE `id` = 'ASR_FunASRServer';

-- PerbaruiFunASRKonfigurasi Model
UPDATE `ai_model_config` SET 
`doc_link` = 'https://github.com/modelscope/FunASR',
`remark` = 'FunASRKonfigurasi Model: 
1. UnduhBerkasmrgreat-server/models/SenseVoiceSmallDirektori
2. Pengenalan Suara (ASR)
3. , Koneksi
4. BerkasSimpantmp/Direktori' WHERE `id` = 'ASR_FunASR';

-- PerbaruiSherpaASRKonfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = 'https://github.com/k2-fsa/sherpa-onnx',
`remark` = 'SherpaASRKonfigurasi: 
1. UnduhBerkasmodels/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17Direktori
2. , , , , Bahasa
3. , Koneksi
4. BerkasSimpantmp/Direktori' WHERE `id` = 'ASR_SherpaASR';

-- PerbaruiASRKonfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = 'https://console.volcengine.com/speech/app',
`remark` = 'ASRKonfigurasi: 
1. BuatAmbilappidaccess_token
2. Pengenalan Suara (ASR)
3. Koneksi
4. BerkasSimpantmp/Direktori
Silakan : 
1. https://console.volcengine.com/speech/app
2. Buat
3. Ambilappidaccess_token
4. File Konfigurasi' WHERE `id` = 'ASR_DoubaoASR';

-- PerbaruiASRKonfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = 'https://console.cloud.tencent.com/cam/capi',
`remark` = 'ASRKonfigurasi: 
1. BuatAmbilappid, secret_idsecret_key
2. Pengenalan Suara (ASR)
3. Koneksi
4. BerkasSimpantmp/Direktori
Silakan : 
1. https://console.cloud.tencent.com/cam/capi AmbilKunci API
2. https://console.cloud.tencent.com/asr/resourcebundle 
3. Ambilappid, secret_idsecret_key
4. File Konfigurasi' WHERE `id` = 'ASR_TencentASR';

-- PerbaruiTTSKonfigurasi Model
-- EdgeTTSKonfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = 'https://github.com/rany2/edge-tts',
`remark` = 'EdgeTTSKonfigurasi: 
1. Edge TTS
2. BahasaSuara
3. , Daftar
4. Koneksi
5. BerkasSimpantmp/Direktori' WHERE `id` = 'TTS_EdgeTTS';

-- TTSKonfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = 'https://console.volcengine.com/speech/service/8',
`remark` = 'TTSKonfigurasi: 
1. https://console.volcengine.com/speech/service/8
2. BuatAmbilappidaccess_token
3. , 30, 100. 2, ttsKesalahan
4. , Suara, , . 
5. File Konfigurasi' WHERE `id` = 'TTS_DoubaoTTS';

-- TTSKonfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = 'https://cloud.siliconflow.cn/account/ak',
`remark` = 'TTSKonfigurasi: 
1. https://cloud.siliconflow.cn/account/ak
2. DaftarAmbilAPIKunci API
3. File Konfigurasi' WHERE `id` = 'TTS_CosyVoiceSiliconflow';

-- CozeTTSKonfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = 'https://www.coze.cn/open/oauth/pats',
`remark` = 'CozeTTSKonfigurasi: 
1. https://www.coze.cn/open/oauth/pats
2. AmbilToken
3. File Konfigurasi' WHERE `id` = 'TTS_CozeCnTTS';

-- FishSpeechKonfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = 'https://github.com/fishaudio/fish-speech',
`remark` = 'FishSpeechKonfigurasi: 
1. FishSpeech
2. Suara
3. , Koneksi
4. BerkasSimpantmp/Direktori
5. : python -m tools.api_server --listen 0.0.0.0:8080 --llama-checkpoint-path "checkpoints/fish-speech-1.5" --decoder-checkpoint-path "checkpoints/fish-speech-1.5/firefly-gan-vq-fsq-8x1024-21hz-generator.pth" --decoder-config-name firefly_gan_vq --compile' WHERE `id` = 'TTS_FishSpeech';

-- GPT-SoVITS V2Konfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = 'https://github.com/RVC-Boss/GPT-SoVITS',
`remark` = 'GPT-SoVITS V2Konfigurasi: 
1. GPT-SoVITS
2. Kloning Suara
3. , Koneksi
4. BerkasSimpantmp/Direktori
: 
1. : python api_v2.py -a 127.0.0.1 -p 9880 -c GPT_SoVITS/configs/demo.yaml' WHERE `id` = 'TTS_GPT_SOVITS_V2';

-- GPT-SoVITS V3Konfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = 'https://github.com/RVC-Boss/GPT-SoVITS',
`remark` = 'GPT-SoVITS V3Konfigurasi: 
1. GPT-SoVITS V3
2. Kloning Suara
3. , Koneksi
4. BerkasSimpantmp/Direktori' WHERE `id` = 'TTS_GPT_SOVITS_V3';

-- MiniMax TTSKonfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = 'https://platform.minimaxi.com/',
`remark` = 'MiniMax TTSKonfigurasi: 
1. MiniMaxBuat
2. Suara, Konfigurasifemale-shaonv
3. Koneksi
4. BerkasSimpantmp/Direktori
Silakan : 
1. https://platform.minimaxi.com/ Daftar
2. https://platform.minimaxi.com/user-center/payment/balance 
3. https://platform.minimaxi.com/user-center/basic-information Ambilgroup_id
4. https://platform.minimaxi.com/user-center/basic-information/interface-key Ambilapi_key
5. File Konfigurasi' WHERE `id` = 'TTS_MinimaxTTS';

-- TTSKonfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = 'https://nls-portal.console.aliyun.com/',
`remark` = 'TTSKonfigurasi: 
1. 
2. Suara, Konfigurasixiaoyun
3. Koneksi
4. BerkasSimpantmp/Direktori
Silakan : 
1. https://nls-portal.console.aliyun.com/ 
2. https://nls-portal.console.aliyun.com/applist Ambilappkey
3. https://nls-portal.console.aliyun.com/overview Ambiltoken
4. File Konfigurasi
: token24, Konfigurasiaccess_key_idaccess_key_secret' WHERE `id` = 'TTS_AliyunTTS';

-- TTSKonfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = 'https://console.cloud.tencent.com/cam/capi',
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
5. File Konfigurasi' WHERE `id` = 'TTS_TencentTTS';

-- 302AI TTSKonfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = 'https://dash.302.ai/',
`remark` = '302AI TTSKonfigurasi: 
1. 302BuatAmbilAPIKunci API
2. Suara, KonfigurasiSuara
3. Koneksi
4. BerkasSimpantmp/Direktori
Silakan : 
1. https://dash.302.ai/ Daftar
2. https://dash.302.ai/apis/list AmbilAPIKunci API
3. File Konfigurasi
: $35/' WHERE `id` = 'TTS_TTS302AI';

-- TTSKonfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = 'https://agentrouter.gizwitsapi.com/panel/token',
`remark` = 'TTSKonfigurasi: 
1. AmbilAPIKunci API
2. Suara, KonfigurasiSuara
3. Koneksi
4. BerkasSimpantmp/Direktori
Silakan : 
1. https://agentrouter.gizwitsapi.com/panel/token AmbilAPIKunci API
2. File Konfigurasi
: DaftarPengguna, 5' WHERE `id` = 'TTS_GizwitsTTS';

-- ACGN TTSKonfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = 'https://acgn.ttson.cn/',
`remark` = 'ACGN TTSKonfigurasi: 
1. ttsontoken
2. PeranSuara, KonfigurasiPeranID: 1695
3. Koneksi
4. BerkasSimpantmp/Direktori
Silakan : 
1. https://acgn.ttson.cn/ PeranDaftar
2. www.ttson.cn token
3. File Konfigurasi
Silakan qq' WHERE `id` = 'TTS_ACGNTTS';

-- OpenAI TTSKonfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = 'https://platform.openai.com/api-keys',
`remark` = 'OpenAI TTSKonfigurasi: 
1. OpenAIAmbilAPIKunci API
2. Suara, Konfigurasionyx
3. Koneksi
4. BerkasSimpantmp/Direktori
Silakan : 
1. https://platform.openai.com/api-keys AmbilAPIKunci API
2. File Konfigurasi
: ' WHERE `id` = 'TTS_OpenAITTS';

-- TTSKonfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = NULL,
`remark` = 'TTSKonfigurasi: 
1. TTS
2. GETPermintaan
3. Koneksi
4. BerkasSimpantmp/Direktori
Konfigurasi: 
1. paramsKonfigurasiPermintaanParameter
2. headersKonfigurasiPermintaan
3. AudioFormat' WHERE `id` = 'TTS_CustomTTS';

-- LLMTTSKonfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = 'https://console.volcengine.com/vei/aigateway/',
`remark` = 'LLMTTSKonfigurasi: 
1. https://console.volcengine.com/vei/aigateway/
2. BuatKunci API, Doubao-Sintesis Suara (TTS)
3. LLM, Doubao-pro-32k-functioncall
4. https://console.volcengine.com/vei/aigateway/tokens-list AmbilKunci API
5. File Konfigurasi
SuaraDaftar: https://www.volcengine.com/docs/6561/1257544' WHERE `id` = 'TTS_VolcesAiGatewayTTS';

-- PerbaruiLLMKonfigurasi Model
-- ChatGLMKonfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = 'https://bigmodel.cn/usercenter/proj-mgmt/apikeys',
`remark` = 'ChatGLMKonfigurasi: 
1. https://bigmodel.cn/usercenter/proj-mgmt/apikeys
2. DaftarAmbilAPIKunci API
3. File Konfigurasi' WHERE `id` = 'LLM_ChatGLMLLM';

-- OllamaKonfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = 'https://ollama.com/',
`remark` = 'OllamaKonfigurasi: 
1. Ollama
2. : ollama pull qwen2.5
3. http://localhost:11434' WHERE `id` = 'LLM_OllamaLLM';

-- Konfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = 'https://bailian.console.aliyun.com/?apiKey=1#/api-key',
`remark` = 'Konfigurasi: 
1. https://bailian.console.aliyun.com/?apiKey=1#/api-key
2. AmbilAPIKunci API
3. File Konfigurasi, Konfigurasiqwen-turbo
4. Parameter: temperature=0.7, max_tokens=500, top_p=1, top_k=50' WHERE `id` = 'LLM_AliLLM';

-- Konfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = 'https://bailian.console.aliyun.com/?apiKey=1#/api-key',
`remark` = 'Konfigurasi: 
1. https://bailian.console.aliyun.com/?apiKey=1#/api-key
2. Ambilapp_idapi_key
3. File Konfigurasi' WHERE `id` = 'LLM_AliAppLLM';

-- Konfigurasi Model
UPDATE `ai_model_config` SET 
`doc_link` = 'https://console.volcengine.com/ark/region:ark+cn-beijing/openManagement',
`remark` = 'Konfigurasi Model: 
1. https://console.volcengine.com/ark/region:ark+cn-beijing/openManagement
2. Doubao-1.5-pro
3. https://console.volcengine.com/ark/region:ark+cn-beijing/apiKey AmbilAPIKunci API
4. File Konfigurasi
5. doubao-1-5-pro-32k-250115
: 500000token' WHERE `id` = 'LLM_DoubaoLLM';

-- DeepSeekKonfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = 'https://platform.deepseek.com/',
`remark` = 'DeepSeekKonfigurasi: 
1. https://platform.deepseek.com/
2. DaftarAmbilAPIKunci API
3. File Konfigurasi' WHERE `id` = 'LLM_DeepSeekLLM';

-- DifyKonfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = 'https://cloud.dify.ai/',
`remark` = 'DifyKonfigurasi: 
1. https://cloud.dify.ai/
2. DaftarAmbilAPIKunci API
3. File Konfigurasi
4. : workflows/run, chat-messages, completion-messages
5. Peran, Dify
: Dify, ' WHERE `id` = 'LLM_DifyLLM';

-- GeminiKonfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = 'https://aistudio.google.com/apikey',
`remark` = 'GeminiKonfigurasi: 
1. Gemini API
2. Konfigurasigemini-2.0-flash
3. Koneksi
4. Konfigurasi
Silakan : 
1. https://aistudio.google.com/apikey
2. BuatAPIKunci API
3. File Konfigurasi
: , Silakan ' WHERE `id` = 'LLM_GeminiLLM';

-- CozeKonfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = 'https://www.coze.cn/open/oauth/pats',
`remark` = 'CozeKonfigurasi: 
1. Coze
2. bot_id, user_idToken
3. Koneksi
Silakan : 
1. https://www.coze.cn/open/oauth/pats
2. AmbilToken
3. bot_iduser_id
4. File Konfigurasi' WHERE `id` = 'LLM_CozeLLM';

-- LM StudioKonfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = 'https://lmstudio.ai/',
`remark` = 'LM StudioKonfigurasi: 
1. LM Studio
2. Konfigurasideepseek-r1-distill-llama-8b@q4_k_m
3. , Koneksi
4. Unduh
: 
1. LM Studio
2. Unduh
3. http://localhost:1234/v1' WHERE `id` = 'LLM_LMStudioLLM';

-- FastGPTKonfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = 'https://cloud.tryfastgpt.ai/account/apikey',
`remark` = 'FastGPTKonfigurasi: 
1. FastGPT
2. Koneksi
3. File Konfigurasiprompttidak valid, FastGPT
4. 
Silakan : 
1. https://cloud.tryfastgpt.ai/account/apikey
2. AmbilAPIKunci API
3. File Konfigurasi' WHERE `id` = 'LLM_FastgptLLM';

-- XinferenceKonfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = 'https://github.com/xorbitsai/inference',
`remark` = 'XinferenceKonfigurasi: 
1. Xinference
2. Konfigurasiqwen2.5:72b-AWQ
3. , Koneksi
4. Mulai
: 
1. Xinference
2. MulaiMuat
3. http://localhost:9997' WHERE `id` = 'LLM_XinferenceLLM';

-- XinferenceKonfigurasi Model
UPDATE `ai_model_config` SET 
`doc_link` = 'https://github.com/xorbitsai/inference',
`remark` = 'XinferenceKonfigurasi Model: 
1. Xinference
2. Konfigurasiqwen2.5:3b-AWQ
3. , Koneksi
4. 
: 
1. Xinference
2. MulaiMuat
3. http://localhost:9997' WHERE `id` = 'LLM_XinferenceSmallLLM';

-- LLMLLMKonfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = 'https://console.volcengine.com/vei/aigateway/',
`remark` = 'LLMLLMKonfigurasi: 
1. LLM
2. Kunci API
3. Koneksi
4. function_call
Silakan : 
1. https://console.volcengine.com/vei/aigateway/
2. BuatKunci API, Doubao-pro-32k-functioncall
3. Sintesis Suara (TTS), Doubao-Sintesis Suara (TTS)
4. https://console.volcengine.com/vei/aigateway/tokens-list AmbilKunci API
5. File Konfigurasi' WHERE `id` = 'LLM_VolcesAiGatewayLLM';

-- PerbaruiMemoryKonfigurasi Model
-- Konfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = NULL,
`remark` = 'Konfigurasi: 
1. Simpan
2. 
3. Konfigurasi
4. ' WHERE `id` = 'Memory_nomem';

-- Konfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = NULL,
`remark` = 'Konfigurasi: 
1. Simpan
2. selected_modulellm
3. DataSimpan, UnggahServer
4. 
5. Konfigurasi' WHERE `id` = 'Memory_mem_local_short';

-- Mem0AIKonfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = 'https://app.mem0.ai/dashboard/api-keys',
`remark` = 'Mem0AIKonfigurasi: 
1. Mem0AISimpan
2. APIKunci API
3. Koneksi
4. 1000
Silakan : 
1. https://app.mem0.ai/dashboard/api-keys
2. AmbilAPIKunci API
3. File Konfigurasi' WHERE `id` = 'Memory_mem0ai';

-- PerbaruiIntentKonfigurasi Model
-- Konfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = NULL,
`remark` = 'Konfigurasi: 
1. 
2. LLMProses
3. Konfigurasi
4. ' WHERE `id` = 'Intent_nointent';

-- LLMKonfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = NULL,
`remark` = 'LLMKonfigurasi: 
1. LLM
2. Defaultselected_module.LLM
3. KonfigurasiLLM(ChatGLMLLM)
4. , ProsesWaktu
5. tidak didukungiot
Konfigurasi: 
1. llmLLM
2. , selected_module.LLM' WHERE `id` = 'Intent_intent_llm';

-- Konfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = NULL,
`remark` = 'Konfigurasi: 
1. LLMfunction_call
2. LLMfunction_call
3. , Proses
4. iot
5. DefaultMuat: 
 - handle_exit_intent(Keluar)
 - play_music()
 - change_role(Peran)
 - get_weather(Cari)
 - get_news(Cari)
Konfigurasi: 
1. functionsKonfigurasiMuat
2. DefaultMuat, Konfigurasi
3. ' WHERE `id` = 'Intent_function_call';

-- PerbaruiVADKonfigurasi Model
-- SileroVADKonfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = 'https://github.com/snakers4/silero-vad',
`remark` = 'SileroVADKonfigurasi: 
1. SileroVADDeteksi Suara (VAD)
2. , Koneksi
3. UnduhBerkasmodels/snakers4_silero-vadDirektori
4. KonfigurasiParameter: 
 - threshold: 0.5()
 - min_silence_duration_ms: 700(Waktu, )
5. , min_silence_duration_ms' WHERE `id` = 'VAD_SileroVAD';
