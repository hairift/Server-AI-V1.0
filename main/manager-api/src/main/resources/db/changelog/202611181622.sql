-- LLM OpenAI KonfigurasiTambah chat_template_kwargs (dict, JSON Teks)
-- vLLM/SGLang OpenAI chat template Parameter( enable_thinking)
-- : DashScope , 
UPDATE `ai_model_provider`
SET `fields` = '[{"key":"base_url","label":"URL","type":"string"},{"key":"model_name","label":"Nama","type":"string"},{"key":"api_key","label":"APIKunci API","type":"string"},{"key":"temperature","label":"","type":"number"},{"key":"max_tokens","label":"Token","type":"number"},{"key":"top_p","label":"top_p","type":"number"},{"key":"top_k","label":"top_k","type":"number"},{"key":"frequency_penalty","label":"","type":"number"},{"key":"chat_template_kwargs","label":"Template(JSON)","type":"dict"}]'
WHERE `id` = 'SYSTEM_LLM_openai';
