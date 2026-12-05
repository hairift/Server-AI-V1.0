package xiaozhi.modules.sys.vo;

import java.util.Date;

import io.swagger.v3.oas.annotations.media.Schema;
import lombok.Data;

/**
 * PenggunaVO
 * @ zjy
 * 
 * @since 2025-3-25
 */
@Data
public class AdminPageUserVO {

 @Schema(description = "Perangkat")
    private String deviceCount;

 @Schema(description = "")
    private String mobile;

 @Schema(description = "Status")
    private Integer status;

 @Schema(description = "Penggunaid")
    private String userid;

 @Schema(description = "DaftarWaktu")
    private Date createDate;
}
