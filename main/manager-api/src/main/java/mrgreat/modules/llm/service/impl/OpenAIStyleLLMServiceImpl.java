package mrgreat.modules.llm.service.impl;

import java.util.HashMap;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;

import org.apache.commons.lang3.StringUtils;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.http.HttpEntity;
import org.springframework.http.HttpHeaders;
import org.springframework.http.HttpMethod;
import org.springframework.http.MediaType;
import org.springframework.http.ResponseEntity;
import org.springframework.stereotype.Service;
import org.springframework.web.client.RestTemplate;

import cn.hutool.json.JSONArray;
import cn.hutool.json.JSONObject;
import cn.hutool.json.JSONUtil;
import lombok.extern.slf4j.Slf4j;
import mrgreat.modules.llm.service.LLMService;
import mrgreat.modules.model.entity.ModelConfigEntity;
import mrgreat.modules.model.service.ModelConfigService;

/**
 * OpenAIAPILLM
 * , DeepSeek, ChatGLMOpenAI API
 */
@Slf4j
@Service
public class OpenAIStyleLLMServiceImpl implements LLMService {

 // NonaktifParameter
    private static final Map<String, Map<String, Object>> THINKING_DISABLED_DOMAINS = new LinkedHashMap<>();
    static {
        THINKING_DISABLED_DOMAINS.put("aliyuncs.com", Map.of("enable_thinking", false));
        Map<String, Object> thinkingDisabled = Map.of("thinking", Map.of("type", "disabled"));
        THINKING_DISABLED_DOMAINS.put("deepseek.com", thinkingDisabled);
        THINKING_DISABLED_DOMAINS.put("bigmodel.cn", thinkingDisabled);
        THINKING_DISABLED_DOMAINS.put("moonshot.cn", thinkingDisabled);
        THINKING_DISABLED_DOMAINS.put("volces.com", thinkingDisabled);
    }

    @Autowired
    private ModelConfigService modelConfigService;

    private final RestTemplate restTemplate = new RestTemplate();

    /**
 * Nonaktif
     */
    private void applyThinkingDisabled(String baseUrl, Map<String, Object> requestBody) {
        for (Map.Entry<String, Map<String, Object>> entry : THINKING_DISABLED_DOMAINS.entrySet()) {
            if (baseUrl.contains(entry.getKey())) {
                requestBody.putAll(entry.getValue());
 log.info(" {} Nonaktif, Parameter: {}", baseUrl, entry.getValue());
                break;
            }
        }
    }

 private static final String DEFAULT_SUMMARY_PROMPT = ", , : \n1, Pengguna, \n2, , , 1800, , Pengguna\n3, PenggunaPerangkat, , , Keluar, Pengguna, \n4, Waktu, PenggunaData, , \n5, PerangkatHasilGagalHasil, Pengguna\n6, , Pengguna, Silakan \n7, , 1800\n8, , xml, , , Simpan, \n9, , Silakan , , \n\n: \n{history_memory}\n\n: \n{conversation}";

 private static final String DEFAULT_TITLE_PROMPT = "Silakan , (15), , : \n{conversation}";

    /**
 * OllamaOpenAI{base_url}/v1, mrgreat-serverollama provider: 
 * , Pengguna, PathAlamat/v1. 
 * null, "Konfigurasi"Validasi
     */
    private static String normalizeOllamaBaseUrl(String baseUrl) {
        if (baseUrl == null) {
            return null;
        }
        String url = baseUrl.trim();
        if (url.isEmpty()) {
            return null;
        }
        while (url.endsWith("/")) {
            url = url.substring(0, url.length() - 1);
        }
        if (url.endsWith("/chat/completions")) {
            url = url.substring(0, url.length() - "/chat/completions".length());
            while (url.endsWith("/")) {
                url = url.substring(0, url.length() - 1);
            }
        }
        if (url.isEmpty()) {
            return null;
        }
        if (url.replaceFirst("^https?://[^/]+", "").isEmpty()) {
            url = url + "/v1";
        }
        return url;
    }

    @Override
    public String generateSummary(String conversation) {
        return generateSummary(conversation, null, null);
    }

    @Override
    public String generateSummaryWithModel(String conversation, String modelId) {
        return generateSummary(conversation, null, modelId);
    }

    @Override
    public String generateSummary(String conversation, String promptTemplate, String modelId) {
        if (!isAvailable()) {
 log.warn("LLM, ");
 return "LLM, ";
        }

        try {
 // Konsol Web MrGreatAmbilLLMKonfigurasi Model
            ModelConfigEntity llmConfig;
            if (modelId != null && !modelId.trim().isEmpty()) {
 // IDAmbilKonfigurasi
                llmConfig = modelConfigService.getModelByIdFromCache(modelId);
            } else {
 // , DefaultKonfigurasi
                llmConfig = getDefaultLLMConfig();
            }

            if (llmConfig == null || llmConfig.getConfigJson() == null) {
 log.error("LLMKonfigurasi Model, modelId: {}", modelId);
 return "LLMKonfigurasi Model";
            }

            JSONObject configJson = llmConfig.getConfigJson();
            String baseUrl = configJson.getStr("base_url");
            String model = configJson.getStr("model_name");
            String apiKey = configJson.getStr("api_key");
            if ("ollama".equalsIgnoreCase(configJson.getStr("type"))) {
                baseUrl = normalizeOllamaBaseUrl(baseUrl);
 // Ollama: api_key"ollama", mrgreat-serverollama.py
                if (StringUtils.isBlank(apiKey)) {
                    apiKey = "ollama";
                }
            }
            Double temperature = configJson.getDouble("temperature");
            Integer maxTokens = configJson.getInt("max_tokens");

            if (StringUtils.isBlank(baseUrl) || StringUtils.isBlank(apiKey)) {
 log.error("LLMKonfigurasi, baseUrlapiKey");
 return "LLMKonfigurasi, ";
            }

 // 
            String prompt = (promptTemplate != null ? promptTemplate : DEFAULT_SUMMARY_PROMPT).replace("{conversation}",
                    conversation);

 // Permintaan
            Map<String, Object> requestBody = new HashMap<>();
            requestBody.put("model", model != null ? model : "gpt-3.5-turbo");

            Map<String, Object> message = new HashMap<>();
            message.put("role", "user");
            message.put("content", prompt);

            requestBody.put("messages", List.of(message));
            requestBody.put("temperature", temperature != null ? temperature : 0.7);
            requestBody.put("max_tokens", maxTokens != null ? maxTokens : 2000);

 // Nonaktif
            applyThinkingDisabled(baseUrl, requestBody);

 // KirimHTTPPermintaan
            HttpHeaders headers = new HttpHeaders();
            headers.setContentType(MediaType.APPLICATION_JSON);
            headers.set("Authorization", "Bearer " + apiKey);

            HttpEntity<Map<String, Object>> entity = new HttpEntity<>(requestBody, headers);

 // API URL
            String apiUrl = baseUrl;
            if (!apiUrl.endsWith("/chat/completions")) {
                if (!apiUrl.endsWith("/")) {
                    apiUrl += "/";
                }
                apiUrl += "chat/completions";
            }

            ResponseEntity<String> response = restTemplate.exchange(
                    apiUrl, HttpMethod.POST, entity, String.class);

            if (response.getStatusCode().is2xxSuccessful()) {
                JSONObject responseJson = JSONUtil.parseObj(response.getBody());
                JSONArray choices = responseJson.getJSONArray("choices");
                if (choices != null && choices.size() > 0) {
                    JSONObject choice = choices.getJSONObject(0);
                    JSONObject messageObj = choice.getJSONObject("message");
                    return messageObj.getStr("content");
                }
            } else {
 log.error("LLM APIGagal, Status: {}, Respons: {}", response.getStatusCode(), response.getBody());
            }
        } catch (Exception e) {
 log.error("LLMPengecualian, modelId: {}", modelId, e);
        }

 return "Gagal, Silakan ";
    }

    @Override
    public String generateSummary(String conversation, String promptTemplate) {
        return generateSummary(conversation, promptTemplate, null);
    }

    @Override
    public String generateSummaryWithHistory(String conversation, String historyMemory, String promptTemplate,
            String modelId) {
        if (!isAvailable()) {
 log.warn("LLM, ");
 return "LLM, ";
        }

        try {
 // Konsol Web MrGreatAmbilLLMKonfigurasi Model
            ModelConfigEntity llmConfig;
            if (modelId != null && !modelId.trim().isEmpty()) {
                llmConfig = modelConfigService.getModelByIdFromCache(modelId);
            } else {
                llmConfig = getDefaultLLMConfig();
            }

            if (llmConfig == null || llmConfig.getConfigJson() == null) {
 log.error("LLMKonfigurasi Model, modelId: {}", modelId);
 return "LLMKonfigurasi Model";
            }

            JSONObject configJson = llmConfig.getConfigJson();
            String baseUrl = configJson.getStr("base_url");
            String model = configJson.getStr("model_name");
            String apiKey = configJson.getStr("api_key");
            if ("ollama".equalsIgnoreCase(configJson.getStr("type"))) {
                baseUrl = normalizeOllamaBaseUrl(baseUrl);
 // Ollama: api_key"ollama", mrgreat-serverollama.py
                if (StringUtils.isBlank(apiKey)) {
                    apiKey = "ollama";
                }
            }

            if (StringUtils.isBlank(baseUrl) || StringUtils.isBlank(apiKey)) {
 log.error("LLMKonfigurasi, baseUrlapiKey");
 return "LLMKonfigurasi, ";
            }

 // , 
            String prompt = (promptTemplate != null ? promptTemplate : DEFAULT_SUMMARY_PROMPT)
 .replace("{history_memory}", historyMemory != null ? historyMemory : "")
                    .replace("{conversation}", conversation);

 // Permintaan
            Map<String, Object> requestBody = new HashMap<>();
            requestBody.put("model", model != null ? model : "gpt-3.5-turbo");

            Map<String, Object> message = new HashMap<>();
            message.put("role", "user");
            message.put("content", prompt);

            requestBody.put("messages", List.of(message));
            requestBody.put("temperature", 0.2);
            requestBody.put("max_tokens", 2000);

 // Nonaktif
            applyThinkingDisabled(baseUrl, requestBody);

 // KirimHTTPPermintaan
            HttpHeaders headers = new HttpHeaders();
            headers.setContentType(MediaType.APPLICATION_JSON);
            headers.set("Authorization", "Bearer " + apiKey);

            HttpEntity<Map<String, Object>> entity = new HttpEntity<>(requestBody, headers);

 // API URL
            String apiUrl = baseUrl;
            if (!apiUrl.endsWith("/chat/completions")) {
                if (!apiUrl.endsWith("/")) {
                    apiUrl += "/";
                }
                apiUrl += "chat/completions";
            }

            ResponseEntity<String> response = restTemplate.exchange(
                    apiUrl, HttpMethod.POST, entity, String.class);

            if (response.getStatusCode().is2xxSuccessful()) {
                JSONObject responseJson = JSONUtil.parseObj(response.getBody());
                JSONArray choices = responseJson.getJSONArray("choices");
                if (choices != null && choices.size() > 0) {
                    JSONObject choice = choices.getJSONObject(0);
                    JSONObject messageObj = choice.getJSONObject("message");
                    return messageObj.getStr("content");
                }
            } else {
 log.error("LLM APIGagal, Status: {}, Respons: {}", response.getStatusCode(), response.getBody());
            }
        } catch (Exception e) {
 log.error("LLMPengecualian, modelId: {}", modelId, e);
        }

 return "Gagal, Silakan ";
    }

    @Override
    public boolean isAvailable() {
        try {
            ModelConfigEntity defaultLLMConfig = getDefaultLLMConfig();
            if (defaultLLMConfig == null || defaultLLMConfig.getConfigJson() == null) {
                return false;
            }

            JSONObject configJson = defaultLLMConfig.getConfigJson();
            String baseUrl = configJson.getStr("base_url");
            String apiKey = configJson.getStr("api_key");

 // Ollama: api_key
            boolean ollama = "ollama".equalsIgnoreCase(configJson.getStr("type"));
            return baseUrl != null && !baseUrl.trim().isEmpty() &&
                    (ollama || (apiKey != null && !apiKey.trim().isEmpty()));
        } catch (Exception e) {
 log.error("LLMPengecualian: ", e);
            return false;
        }
    }

    @Override
    public boolean isAvailable(String modelId) {
        try {
            if (modelId == null || modelId.trim().isEmpty()) {
                return isAvailable();
            }

 // IDAmbilKonfigurasi
            ModelConfigEntity modelConfig = modelConfigService.getModelByIdFromCache(modelId);
            if (modelConfig == null || modelConfig.getConfigJson() == null) {
 log.warn("LLMKonfigurasi Model, modelId: {}", modelId);
                return false;
            }

            JSONObject configJson = modelConfig.getConfigJson();
            String baseUrl = configJson.getStr("base_url");
            String apiKey = configJson.getStr("api_key");

 // Ollama: api_key
            boolean ollama = "ollama".equalsIgnoreCase(configJson.getStr("type"));
            return baseUrl != null && !baseUrl.trim().isEmpty() &&
                    (ollama || (apiKey != null && !apiKey.trim().isEmpty()));
        } catch (Exception e) {
 log.error("LLMPengecualian, modelId: {}", modelId, e);
            return false;
        }
    }

    /**
 * Konsol Web MrGreatAmbilDefaultLLMKonfigurasi Model
     */
    private ModelConfigEntity getDefaultLLMConfig() {
        try {
 // AmbilAktifLLMKonfigurasi Model
            List<ModelConfigEntity> llmConfigs = modelConfigService.getEnabledModelsByType("LLM");
            if (llmConfigs == null || llmConfigs.isEmpty()) {
                return null;
            }

 // DefaultKonfigurasi, DefaultKonfigurasiAktifKonfigurasi
            for (ModelConfigEntity config : llmConfigs) {
                if (config.getIsDefault() != null && config.getIsDefault() == 1) {
                    return config;
                }
            }

            return llmConfigs.get(0);
        } catch (Exception e) {
 log.error("AmbilLLMKonfigurasi ModelPengecualian: ", e);
            return null;
        }
    }

    @Override
    public String generateTitle(String conversation, String modelId) {
        if (!isAvailable()) {
 log.warn("LLM, ");
            return null;
        }

        try {
            ModelConfigEntity llmConfig;
            if (modelId != null && !modelId.trim().isEmpty()) {
                llmConfig = modelConfigService.getModelByIdFromCache(modelId);
            } else {
                llmConfig = getDefaultLLMConfig();
            }

            if (llmConfig == null || llmConfig.getConfigJson() == null) {
 log.error("LLMKonfigurasi Model, modelId: {}", modelId);
                return null;
            }

            JSONObject configJson = llmConfig.getConfigJson();
            String baseUrl = configJson.getStr("base_url");
            String model = configJson.getStr("model_name");
            String apiKey = configJson.getStr("api_key");
            if ("ollama".equalsIgnoreCase(configJson.getStr("type"))) {
                baseUrl = normalizeOllamaBaseUrl(baseUrl);
 // Ollama: api_key"ollama", mrgreat-serverollama.py
                if (StringUtils.isBlank(apiKey)) {
                    apiKey = "ollama";
                }
            }

            if (StringUtils.isBlank(baseUrl) || StringUtils.isBlank(apiKey)) {
 log.error("LLMKonfigurasi, baseUrlapiKey");
                return null;
            }

            String prompt = DEFAULT_TITLE_PROMPT.replace("{conversation}", conversation);

            Map<String, Object> requestBody = new HashMap<>();
            requestBody.put("model", model != null ? model : "gpt-3.5-turbo");

            Map<String, Object> message = new HashMap<>();
            message.put("role", "user");
            message.put("content", prompt);

            requestBody.put("messages", List.of(message));
            requestBody.put("temperature", 0.3);
            requestBody.put("max_tokens", 50);

 // Nonaktif
            applyThinkingDisabled(baseUrl, requestBody);

            HttpHeaders headers = new HttpHeaders();
            headers.setContentType(MediaType.APPLICATION_JSON);
            headers.set("Authorization", "Bearer " + apiKey);

            HttpEntity<Map<String, Object>> entity = new HttpEntity<>(requestBody, headers);

            String apiUrl = baseUrl;
            if (!apiUrl.endsWith("/chat/completions")) {
                if (!apiUrl.endsWith("/")) {
                    apiUrl += "/";
                }
                apiUrl += "chat/completions";
            }

            ResponseEntity<String> response = restTemplate.exchange(
                    apiUrl, HttpMethod.POST, entity, String.class);

            if (response.getStatusCode().is2xxSuccessful()) {
                JSONObject responseJson = JSONUtil.parseObj(response.getBody());
                JSONArray choices = responseJson.getJSONArray("choices");
                if (choices != null && choices.size() > 0) {
                    JSONObject choice = choices.getJSONObject(0);
                    JSONObject messageObj = choice.getJSONObject("message");
                    String title = messageObj.getStr("content");
                    if (StringUtils.isNotBlank(title)) {
                        title = title.trim().replaceAll("[，。！？、：；''\"\"【】（）]", "");
                        if (title.length() > 15) {
                            title = title.substring(0, 15);
                        }
                        return title;
                    }
                }
            } else {
 log.error("LLM APIGagal, Status: {}, Respons: {}", response.getStatusCode(), response.getBody());
            }
        } catch (Exception e) {
 log.error("LLMPengecualian, modelId: {}", modelId, e);
        }

        return null;
    }
}
