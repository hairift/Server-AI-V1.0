package mrgreat.modules.agent.dto;

import java.io.Serializable;
import java.math.BigDecimal;
import java.util.HashMap;
import java.util.List;
import java.util.Map;

import com.fasterxml.jackson.core.type.TypeReference;
import io.swagger.v3.oas.annotations.media.Schema;
import lombok.Data;
import mrgreat.common.utils.JsonUtils;

/**
 * Agen AIPerbaruiDTO
 * PerbaruiAgen AI, id, PerbaruiAgen AI
 * , Perbarui
 */
@Data
@Schema(description = "Agen AIPerbarui")
public class AgentUpdateDTO implements Serializable {
    private static final long serialVersionUID = 1L;

 @Schema(description = "Agen AI", example = "AGT_1234567890", nullable = true)
    private String agentCode;

 @Schema(description = "Agen AINama", example = "", nullable = true)
    private String agentName;

 @Schema(description = "Pengenalan Suara (ASR)", example = "asr_model_02", nullable = true)
    private String asrModelId;

 @Schema(description = "Deteksi Suara (VAD)", example = "vad_model_02", nullable = true)
    private String vadModelId;

 @Schema(description = "Model Bahasa (LLM)", example = "llm_model_02", nullable = true)
    private String llmModelId;

 @Schema(description = "", example = "slm_model_02", nullable = true)
    private String slmModelId;

 @Schema(description = "VLLM", example = "vllm_model_02", requiredMode = Schema.RequiredMode.NOT_REQUIRED)
    private String vllmModelId;

 @Schema(description = "Sintesis Suara (TTS)", example = "tts_model_02", requiredMode = Schema.RequiredMode.NOT_REQUIRED)
    private String ttsModelId;

 @Schema(description = "Suara", example = "voice_02", nullable = true)
    private String ttsVoiceId;

 @Schema(description = "SuaraBahasa", example = "", nullable = true)
    private String ttsLanguage;

 @Schema(description = "TTS", example = "50", nullable = true)
    private Integer ttsVolume;

 @Schema(description = "TTS", example = "50", nullable = true)
    private Integer ttsRate;

 @Schema(description = "TTS", example = "50", nullable = true)
    private Integer ttsPitch;

 @Schema(description = "", example = "mem_model_02", nullable = true)
    private String memModelId;

 @Schema(description = "", example = "intent_model_02", nullable = true)
    private String intentModelId;

 @Schema(description = "", nullable = true)
    private List<FunctionInfo> functions;

 @Schema(description = "PeranParameter", example = ", Pengguna", nullable = true)
    private String systemPrompt;

 @Schema(description = "", example = ", , \n"
 + ", user, ", nullable = true)
    private String summaryMemory;

 @Schema(description = "Konfigurasi(0 1Teks 2Teks)", example = "3", nullable = true)
    private Integer chatHistoryConf;

 @Schema(description = "Bahasa", example = "zh_CN", nullable = true)
    private String langCode;

 @Schema(description = "", example = "", nullable = true)
    private String language;

 @Schema(description = "", example = "1", nullable = true)
    private Integer sort;

 @Schema(description = "Konfigurasi", nullable = true)
    private List<ContextProviderDTO> contextProviders;

 @Schema(description = "BerkasIDDaftar", nullable = true)
    private List<String> correctWordFileIds;

 @Schema(description = "NamaDaftar", nullable = true)
    private List<String> tagNames;

 @Schema(description = "IDDaftar", nullable = true)
    private List<String> tagIds;

    @Data
 @Schema(description = "")
    public static class FunctionInfo implements Serializable {
        private static final TypeReference<HashMap<String, Object>> PARAM_INFO_TYPE = new TypeReference<>() {
        };

 @Schema(description = "ID", example = "plugin_01")
        private String pluginId;

 @Schema(description = "Parameter", nullable = true)
        private HashMap<String, Object> paramInfo = new HashMap<>();

        public void setParamInfo(Object paramInfo) {
            this.paramInfo = normalizeParamInfo(paramInfo);
        }

        private static HashMap<String, Object> normalizeParamInfo(Object paramInfo) {
            if (paramInfo == null) {
                return new HashMap<>();
            }
            if (paramInfo instanceof String value) {
                if (value.trim().isEmpty()) {
                    return new HashMap<>();
                }
                return JsonUtils.parseObject(value, PARAM_INFO_TYPE);
            }
            if (paramInfo instanceof Map<?, ?> value) {
                HashMap<String, Object> normalized = new HashMap<>();
                value.forEach((key, val) -> {
                    if (key != null) {
                        normalized.put(String.valueOf(key), val);
                    }
                });
                return normalized;
            }
            return JsonUtils.parseObject(JsonUtils.toJsonString(paramInfo), PARAM_INFO_TYPE);
        }

        private static final long serialVersionUID = 1L;
    }
}
