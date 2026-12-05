-- TambahpowermemPenyedia
INSERT INTO `ai_model_provider` (`id`, `model_type`, `provider_code`, `name`, `fields`, `sort`, `creator`, `create_date`, `updater`, `update_date`)
VALUES ('SYSTEM_Memory_powermem', 'Memory', 'powermem', 'PowerMem', '[
 {"key":"enable_user_profile","label":"AktifPengguna","type":"boolean"},
 {"key":"llm_provider","label":"LLM","type":"string"},
 {"key":"llm_api_key","label":"LLM APIKunci API","type":"string"},
 {"key":"llm_model","label":"LLM","type":"string"},
 {"key":"openai_base_url","label":"OpenAIURL","type":"string"},
 {"key":"embedding_provider","label":"Embedding","type":"string"},
 {"key":"embedding_api_key","label":"Embedding APIKunci API","type":"string"},
 {"key":"embedding_model","label":"Embedding","type":"string"},
 {"key":"embedding_openai_base_url","label":"Embedding OpenAIURL","type":"string"},
 {"key":"embedding_dims","label":"Embedding","type":"integer"},
 {"key":"vector_store","label":"Konfigurasi(JSON)","type":"dict"}
]', 4, 1, NOW(), 1, NOW());

-- TambahPowerMemKonfigurasi Model
INSERT INTO `ai_model_config` VALUES (
  'Memory_powermem',
  'Memory',
  'powermem',
 'PowerMem',
  0,
  1,
 '{\"type\": \"powermem\", \"enable_user_profile\": true, \"llm_provider\": \"openai\", \"llm_api_key\": \"LLM APIKunci API\", \"llm_model\": \"qwen-plus\", \"openai_base_url\": \"\", \"embedding_provider\": \"openai\", \"embedding_api_key\": \"APIKunci API\", \"embedding_model\": \"text-embedding-v4\", \"embedding_openai_base_url\": \"https://api.openai.com/v1\", \"embedding_dims\": \"\", \"vector_store\": {\"provider\": \"sqlite\", \"config\": {}}}',
  NULL,
  NULL,
  4,
  NULL,
  NULL,
  NULL,
  NULL
);


-- PowerMemKonfigurasi
UPDATE `ai_model_config` SET
`doc_link` = 'https://github.com/oceanbase/powermem',
`remark` = 'PowerMemOceanBaseagent, LLM
GitHub: https://github.com/oceanbase/powermem
: https://www.powermem.ai/
: https://github.com/oceanbase/powermem/tree/main/examples

[]
PowerMem, LLMData: 
- sqlite + LLM(glm-4-flash) = 
- LLMData = 

[enable_user_profile]Pengguna
- false: (AsyncMemory)
- true: Pengguna(UserMemory), Pengguna
- Pengguna: oceanbase, seekdb, sqlite (powermem 0.3.0+)

[llm]LLMKonfigurasi - Pengguna
 provider: LLM, : 
 - qwen: (https://bailian.console.aliyun.com/?apiKey=1#/api-key)
 - openai: OpenAI
 - zhipu: AI (https://bigmodel.cn/usercenter/proj-mgmt/apikeys) - glm-4-flash
 config: LLMKonfigurasiParameter
 - api_key: APIKunci API ()
 - model: Nama, qwen-plus, glm-4-flash 
 - openai_base_url: Alamat (), https://api.openai.com/v1
 : 
    {"provider": "zhipu", "config": {"api_key": "your_key", "model": "glm-4-flash"}}
    {"provider": "qwen", "config": {"api_key": "your_key", "model": "qwen-plus"}}

[embedder]EmbeddingKonfigurasi - 
 provider: , : 
 - qwen: 
 - openai: OpenAI
 config: EmbeddingKonfigurasiParameter
 - api_key: APIKunci API ()
 - model: Nama, text-embedding-v4, text-embedding-3-small 
 - openai_base_url: Alamat ()
 - embedding_dims: (), 1536Konfigurasi
 : 
    {"provider": "openai", "config": {"api_key": "your_key", "model": "text-embedding-v4", "openai_base_url": "https://dashscope.aliyuncs.com/compatible-mode/v1"}}

[vector_store]DataKonfigurasi - 
 provider: DataTipe, : 
 - sqlite: Data (, Konfigurasi)
 - oceanbase: OceanBaseData (, )
 - seekdb: SeekDB (, AI)
 - postgres: PostgreSQLData

 SQLiteKonfigurasi (Konfigurasi):
    {"provider": "sqlite", "config": {}}

 OceanBaseKonfigurasi:
    {"provider": "oceanbase", "config": {
      "host": "127.0.0.1",
      "port": 2881,
      "user": "root@test",
      "password": "your_password",
      "db_name": "powermem",
      "collection_name": "memories",
      "embedding_model_dims": 1024
    }}
 : 
 - collection_name: Default, BuatKesalahanSilakan HapusNama
 - embedding_model_dims: , embedder
 : embedding-21024, embedding-32048

[Konfigurasi]
1. : 
 - LLM: zhipu + glm-4-flash ()
 - Embedder: text-embedding-v4
   - Database: sqlite

2. : 
 - LLM: qwen-plus 
   - Embedder: text-embedding-v4
 - Database: oceanbase seekdb
'
WHERE `id` = 'Memory_powermem';
