package xiaozhi.modules.agent.entity;

import java.math.BigDecimal;
import java.util.Date;

import com.baomidou.mybatisplus.annotation.IdType;
import com.baomidou.mybatisplus.annotation.TableId;
import com.baomidou.mybatisplus.annotation.TableName;

import io.swagger.v3.oas.annotations.media.Schema;
import lombok.Data;

@Data
@TableName("ai_agent")
@Schema(description = "Agen AI")
public class AgentEntity {

    @TableId(type = IdType.ASSIGN_UUID)
 @Schema(description = "Agen AI")
    private String id;

 @Schema(description = "PenggunaID")
    private Long userId;

 @Schema(description = "Agen AI")
    private String agentCode;

 @Schema(description = "Agen AINama")
    private String agentName;

 @Schema(description = "Pengenalan Suara (ASR)")
    private String asrModelId;

 @Schema(description = "Deteksi Suara (VAD)")
    private String vadModelId;

 @Schema(description = "Model Bahasa (LLM)")
    private String llmModelId;

 @Schema(description = "")
    private String slmModelId;

 @Schema(description = "VLLM")
    private String vllmModelId;

 @Schema(description = "Sintesis Suara (TTS)")
    private String ttsModelId;

 @Schema(description = "Suara")
    private String ttsVoiceId;

 @Schema(description = "SuaraBahasa")
    private String ttsLanguage;

 @Schema(description = "TTS")
    private Integer ttsVolume;

 @Schema(description = "TTS")
    private Integer ttsRate;

 @Schema(description = "TTS")
    private Integer ttsPitch;

 @Schema(description = "")
    private String memModelId;

 @Schema(description = "")
    private String intentModelId;

 @Schema(description = "Konfigurasi(0 1Teks 2Teks)")
    private Integer chatHistoryConf;

 @Schema(description = "PeranParameter")
    private String systemPrompt;

 @Schema(description = "", example = ", , \n" +
 ", user, ", requiredMode = Schema.RequiredMode.NOT_REQUIRED)
    private String summaryMemory;

 @Schema(description = "Bahasa")
    private String langCode;

 @Schema(description = "")
    private String language;

 @Schema(description = "")
    private Integer sort;

 @Schema(description = "Buat")
    private Long creator;

 @Schema(description = "BuatWaktu")
    private Date createdAt;

 @Schema(description = "Perbarui")
    private Long updater;

 @Schema(description = "PerbaruiWaktu")
    private Date updatedAt;
}
