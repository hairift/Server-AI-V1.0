package mrgreat.modules.model.dto;

import java.io.Serializable;
import java.util.Date;

import com.baomidou.mybatisplus.annotation.FieldFill;
import com.baomidou.mybatisplus.annotation.TableField;
import com.baomidou.mybatisplus.extension.handlers.JacksonTypeHandler;

import io.swagger.v3.oas.annotations.media.Schema;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotNull;
import lombok.Data;
import mrgreat.common.validator.group.UpdateGroup;

@Data
@Schema(description = "Penyedia/")
public class ModelProviderDTO implements Serializable {
 @Schema(description = "")
 @NotBlank(message = "idtidak boleh kosong", groups = UpdateGroup.class)
    private String id;

 @Schema(description = "Tipe(Memory/ASR/VAD/LLM/TTS)")
 @NotBlank(message = "modelTypetidak boleh kosong")
    private String modelType;

 @Schema(description = "PenyediaTipe")
 @NotBlank(message = "providerCodetidak boleh kosong")
    private String providerCode;

 @Schema(description = "PenyediaNama")
 @NotBlank(message = "nametidak boleh kosong")
    private String name;

 @Schema(description = "PenyediaDaftar(JSONFormat)")
    @TableField(typeHandler = JacksonTypeHandler.class)
 @NotBlank(message = "fields(JSONFormat)tidak boleh kosong")
    private String fields;

 @Schema(description = "")
 @NotNull(message = "sorttidak boleh kosong")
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
