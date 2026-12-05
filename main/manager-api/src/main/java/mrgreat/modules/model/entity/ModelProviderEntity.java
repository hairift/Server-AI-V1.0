package mrgreat.modules.model.entity;

import java.util.Date;

import com.baomidou.mybatisplus.annotation.IdType;
import com.baomidou.mybatisplus.annotation.TableId;
import com.baomidou.mybatisplus.annotation.TableName;

import io.swagger.v3.oas.annotations.media.Schema;
import lombok.Data;

@Data
@TableName("ai_model_provider")
@Schema(description = "Penyedia")
public class ModelProviderEntity {

    @TableId(type = IdType.ASSIGN_UUID)
 @Schema(description = "")
    private String id;

 @Schema(description = "Tipe(Memory/ASR/VAD/LLM/TTS)")
    private String modelType;

 @Schema(description = "PenyediaTipe, openai, ")
    private String providerCode;

 @Schema(description = "PenyediaNama")
    private String name;

 @Schema(description = "PenyediaDaftar(JSONFormat)")
    private String fields;

 @Schema(description = "")
    private Integer sort;

 @Schema(description = "Buat")
    private Long creator;

 @Schema(description = "BuatWaktu")
    private Date createDate;

 @Schema(description = "Perbarui")
    private Long updater;

 @Schema(description = "PerbaruiWaktu")
    private Date updateDate;
}
