package mrgreat.modules.model.dto;

import java.io.Serial;

import cn.hutool.json.JSONObject;
import io.swagger.v3.oas.annotations.media.Schema;
import lombok.Data;

@Data
@Schema(description = "Penyedia/")
public class ModelConfigBodyDTO {

    @Serial
    private static final long serialVersionUID = 1L;

 @Schema(description = "ID,")
    private String id;

 @Schema(description = "(AliLLM, DoubaoTTS)")
    private String modelCode;

 @Schema(description = "Nama")
    private String modelName;

 @Schema(description = "DefaultKonfigurasi(0 1)")
    private Integer isDefault;

 @Schema(description = "Aktif")
    private Integer isEnabled;

 @Schema(description = "Konfigurasi Model(JSONFormat)")
    private JSONObject configJson;

 @Schema(description = "Dokumen")
    private String docLink;

 @Schema(description = "Catatan")
    private String remark;

 @Schema(description = "")
    private Integer sort;
}
