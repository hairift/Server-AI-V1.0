package mrgreat.modules.sys.vo;

import io.swagger.v3.oas.annotations.media.Schema;
import lombok.Data;

import java.io.Serializable;
import java.util.Date;

/**
 * KamusTipeVO
 */
@Data
@Schema(description = "KamusTipeVO")
public class SysDictTypeVO implements Serializable {
 @Schema(description = "")
    private Long id;

 @Schema(description = "KamusTipe")
    private String dictType;

 @Schema(description = "KamusNama")
    private String dictName;

 @Schema(description = "Catatan")
    private String remark;

 @Schema(description = "")
    private Integer sort;

 @Schema(description = "Buat")
    private Long creator;

 @Schema(description = "BuatNama")
    private String creatorName;

 @Schema(description = "BuatWaktu")
    private Date createDate;

 @Schema(description = "Perbarui")
    private Long updater;

 @Schema(description = "PerbaruiNama")
    private String updaterName;

 @Schema(description = "PerbaruiWaktu")
    private Date updateDate;
}
