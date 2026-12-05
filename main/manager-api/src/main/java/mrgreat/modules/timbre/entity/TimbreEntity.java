package mrgreat.modules.timbre.entity;

import java.util.Date;

import com.baomidou.mybatisplus.annotation.FieldFill;
import com.baomidou.mybatisplus.annotation.FieldStrategy;
import com.baomidou.mybatisplus.annotation.TableField;
import com.baomidou.mybatisplus.annotation.TableName;

import io.swagger.v3.oas.annotations.media.Schema;
import lombok.Data;
import lombok.EqualsAndHashCode;

/**
 * Suara
 * 
 * @author zjy
 * @since 2025-3-21
 */
@Data
@EqualsAndHashCode(callSuper = false)
@TableName("ai_tts_voice")
@Schema(description = "Suara")
public class TimbreEntity {

    @Schema(description = "id")
    private String id;

 @Schema(description = "Bahasa")
    private String languages;

 @Schema(description = "SuaraNama")
    private String name;

 @Schema(description = "Catatan")
    private String remark;

 @Schema(description = "AudioPath")
    private String referenceAudio;

 @Schema(description = "Teks")
    private String referenceText;

 @Schema(description = "")
    @TableField(updateStrategy = FieldStrategy.NOT_NULL)
    private Long sort;

 @Schema(description = " TTS ")
    private String ttsModelId;

 @Schema(description = "Suara")
    private String ttsVoice;

 @Schema(description = "AudioAlamat")
    private String voiceDemo;

 @Schema(description = "Perbarui")
    @TableField(fill = FieldFill.UPDATE)
    private Long updater;

 @Schema(description = "PerbaruiWaktu")
    @TableField(fill = FieldFill.UPDATE)
    private Date updateDate;

 @Schema(description = "Buat")
    @TableField(fill = FieldFill.INSERT)
    private Long creator;

 @Schema(description = "BuatWaktu")
    @TableField(fill = FieldFill.INSERT)
    private Date createDate;

}
