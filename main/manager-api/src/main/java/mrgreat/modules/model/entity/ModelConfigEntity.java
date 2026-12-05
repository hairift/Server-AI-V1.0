package mrgreat.modules.model.entity;

import java.util.Date;

import com.baomidou.mybatisplus.annotation.FieldFill;
import com.baomidou.mybatisplus.annotation.TableField;
import com.baomidou.mybatisplus.annotation.TableName;
import com.baomidou.mybatisplus.extension.handlers.JacksonTypeHandler;

import cn.hutool.json.JSONObject;
import io.swagger.v3.oas.annotations.media.Schema;
import lombok.Data;

@Data
@TableName(value = "ai_model_config", autoResultMap = true)
@Schema(description = "Konfigurasi Model")
public class ModelConfigEntity {

 @Schema(description = "")
    private String id;

 @Schema(description = "Tipe(Memory/ASR/VAD/LLM/TTS)")
    private String modelType;

 @Schema(description = "(AliLLM, DoubaoTTS)")
    private String modelCode;

 @Schema(description = "Nama")
    private String modelName;

 @Schema(description = "DefaultKonfigurasi(0 1)")
    private Integer isDefault;

 @Schema(description = "Aktif")
    private Integer isEnabled;

    @TableField(typeHandler = JacksonTypeHandler.class)
 @Schema(description = "Konfigurasi Model(JSONFormat)")
    private JSONObject configJson;

 @Schema(description = "Dokumen")
    private String docLink;

 @Schema(description = "Catatan")
    private String remark;

 @Schema(description = "")
    private Integer sort;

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
