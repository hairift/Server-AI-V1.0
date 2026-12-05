delete from `ai_model_config` where id = 'LLM_XunfeiSparkLLM';
INSERT INTO `ai_model_config` VALUES ('LLM_XunfeiSparkLLM', 'LLM', 'LLM', 'LLM', 0, 1, '{"type": "openai", "model_name": "generalv3.5", "base_url": "https://spark-api-open.xf-yun.com/v1", "api_password": "api_password", "temperature": 0.5, "max_tokens": 2048, "top_p": 1.0, "frequency_penalty": 0.0}', 'https://www.xfyun.cn/doc/spark/HTTP%E8%B0%83%E7%94%A8%E6%96%87%E6%A1%A3.html', 'LLM, , Teks', 14, NULL, NULL, NULL, NULL);

-- PerbaruiKonfigurasi ModelDokumen
UPDATE `ai_model_config` SET
`doc_link` = 'https://www.xfyun.cn/doc/spark/HTTP%E8%B0%83%E7%94%A8%E6%96%87%E6%A1%A3.html',
`remark` = 'Konfigurasi Model: 
1. Masuk https://www.xfyun.cn/, api_password,api_password
2. BuatLLMAmbilAPI Password
3. Parameter: 
 - api_password: API Password, Buat
 - model_name: Nama, generalv3.5, generalv3
 - base_url: APIAlamat, Defaulthttps://spark-api-open.xf-yun.com/v1
 - temperature: Parameter, , 0-1, Default0.5
 - max_tokens: token, Default2048
 - top_p: Parameter, , Default1.0
 - frequency_penalty: , , Default0.0
4. api_password,api_password. 
' WHERE `id` = 'LLM_XunfeiSparkLLM';