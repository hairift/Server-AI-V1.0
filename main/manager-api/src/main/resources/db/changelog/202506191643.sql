-- LLMKonfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = NULL,
`remark` = 'LLMKonfigurasi: 
1. LLM
2. Defaultselected_module.LLM
3. KonfigurasiLLM(ChatGLMLLM)
4. , ProsesWaktu
Konfigurasi: 
1. llmLLM
2. , selected_module.LLM' WHERE `id` = 'Intent_intent_llm';

-- Konfigurasi
UPDATE `ai_model_config` SET 
`doc_link` = NULL,
`remark` = 'Konfigurasi: 
1. LLMfunction_call
2. LLMfunction_call
3. , Proses' WHERE `id` = 'Intent_function_call';