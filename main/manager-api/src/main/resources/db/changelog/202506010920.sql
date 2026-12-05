-- VLLMPenyedia
delete from `ai_model_provider` where id = 'SYSTEM_VLLM_openai';
INSERT INTO `ai_model_provider` (`id`, `model_type`, `provider_code`, `name`, `fields`, `sort`, `creator`, `create_date`, `updater`, `update_date`) VALUES
('SYSTEM_VLLM_openai', 'VLLM', 'openai', 'OpenAI', '[{"key":"base_url","label":"URL","type":"string"},{"key":"model_name","label":"Nama","type":"string"},{"key":"api_key","label":"APIKunci API","type":"string"}]', 9, 1, NOW(), 1, NOW());

-- VLLMKonfigurasi Model
delete from `ai_model_config` where id = 'VLLM_ChatGLMVLLM';
INSERT INTO `ai_model_config` VALUES ('VLLM_ChatGLMVLLM', 'VLLM', 'ChatGLMVLLM', 'AI', 1, 1, '{\"type\": \"openai\", \"model_name\": \"glm-4v-flash\", \"base_url\": \"https://open.bigmodel.cn/api/paas/v4/\", \"api_key\": \"api_key\"}', NULL, NULL, 1, NULL, NULL, NULL, NULL);

-- PerbaruiDokumen
UPDATE `ai_model_config` SET 
`doc_link` = 'https://bigmodel.cn/usercenter/proj-mgmt/apikeys',
`remark` = 'AIKonfigurasi: 
1. https://bigmodel.cn/usercenter/proj-mgmt/apikeys
2. DaftarAmbilAPIKunci API
3. File Konfigurasi' WHERE `id` = 'VLLM_ChatGLMVLLM';


-- Parameter
INSERT INTO `sys_params` (id, param_code, param_value, value_type, param_type, remark) VALUES (113, 'server.http_port', '8003', 'number', 1, 'httpPort, Mulai');
INSERT INTO `sys_params` (id, param_code, param_value, value_type, param_type, remark) VALUES (114, 'server.vision_explain', 'null', 'string', 1, 'Alamat, Perangkat, ;');

-- Agen AIVLLMKonfigurasi Model
ALTER TABLE `ai_agent` 
ADD COLUMN `vllm_model_id` varchar(32) NULL DEFAULT 'VLLM_ChatGLMVLLM' COMMENT '' AFTER `llm_model_id`;

-- Agen AIVLLMKonfigurasi Model
ALTER TABLE `ai_agent_template` 
ADD COLUMN `vllm_model_id` varchar(32) NULL DEFAULT 'VLLM_ChatGLMVLLM' COMMENT '' AFTER `llm_model_id`;