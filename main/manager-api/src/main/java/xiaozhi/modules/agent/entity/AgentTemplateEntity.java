package xiaozhi.modules.agent.entity;

import java.io.Serializable;
import java.math.BigDecimal;
import java.util.Date;

import com.baomidou.mybatisplus.annotation.IdType;
import com.baomidou.mybatisplus.annotation.TableField;
import com.baomidou.mybatisplus.annotation.TableId;
import com.baomidou.mybatisplus.annotation.TableName;

import lombok.Data;

/**
 * Agen AIKonfigurasiTemplate
 * 
 * @TableName ai_agent_template
 */
@TableName(value = "ai_agent_template")
@Data
public class AgentTemplateEntity implements Serializable {
    /**
 * Agen AI
     */
    @TableId(type = IdType.ASSIGN_UUID)
    private String id;

    /**
 * Agen AI
     */
    private String agentCode;

    /**
 * Agen AINama
     */
    private String agentName;

    /**
 * Pengenalan Suara (ASR)
     */
    private String asrModelId;

    /**
 * Deteksi Suara (VAD)
     */
    private String vadModelId;

    /**
 * Model Bahasa (LLM)
     */
    private String llmModelId;

    /**
 * VLLM
     */
    private String vllmModelId;

    /**
 * Sintesis Suara (TTS)
     */
    private String ttsModelId;

    /**
 * Suara
     */
    private String ttsVoiceId;

    /**
 * SuaraBahasa
     */
    private String ttsLanguage;

    /**
 * TTS
     */
    private Integer ttsVolume;

    /**
 * TTS
     */
    private Integer ttsRate;

    /**
 * TTS
     */
    private Integer ttsPitch;

    /**
 * 
     */
    private String memModelId;

    /**
 * 
     */
    private String intentModelId;

    /**
 * Konfigurasi(0 1Teks 2Teks)
     */
    private Integer chatHistoryConf;

    /**
 * PeranParameter
     */
    private String systemPrompt;

    /**
 * 
     */
    private String summaryMemory;
    /**
 * Bahasa
     */
    private String langCode;

    /**
 * 
     */
    private String language;

    /**
 * 
     */
    private Integer sort;

    /**
 * Buat ID
     */
    private Long creator;

    /**
 * BuatWaktu
     */
    private Date createdAt;

    /**
 * Perbarui ID
     */
    private Long updater;

    /**
 * PerbaruiWaktu
     */
    private Date updatedAt;

    @TableField(exist = false)
    private static final long serialVersionUID = 1L;
}