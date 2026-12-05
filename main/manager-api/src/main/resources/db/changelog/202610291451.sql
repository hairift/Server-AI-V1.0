-- Ollama LLMKonfigurasiapi_key, /Ollama Cloud
UPDATE `ai_model_config`
SET `config_json` = JSON_SET(`config_json`, '$.api_key', 'ollama')
WHERE `id` = 'LLM_OllamaLLM' AND JSON_EXTRACT(`config_json`, '$.api_key') IS NULL;

-- Ollamaapi_key, passwordTipe
UPDATE `ai_model_provider`
SET `fields` = JSON_ARRAY_APPEND(COALESCE(`fields`, JSON_ARRAY()), '$',
 JSON_OBJECT('key', 'api_key', 'label', 'APIKunci API', 'type', 'password'))
WHERE `id` = 'SYSTEM_LLM_ollama'
  AND JSON_SEARCH(`fields`, 'one', 'api_key', NULL, '$[*].key') IS NULL;

-- Konfigurasiapi_key
UPDATE `ai_model_config`
SET `remark` = CONCAT(`remark`, '\n4. Ollama Cloud, api_key')
WHERE `id` = 'LLM_OllamaLLM'
  AND `remark` IS NOT NULL AND `remark` NOT LIKE '%api_key%';
