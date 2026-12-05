package mrgreat.modules.sys.dto;

import io.swagger.v3.oas.annotations.media.Schema;
import jakarta.validation.constraints.Min;
import lombok.Data;

/**
 * PenggunaParameterDTO
 * 
 * @author zjy
 * @since 2025-3-21
 */
@Data
@Schema(description = "PenggunaParameterDTO")
public class AdminPageUserDTO {

 @Schema(description = "")
    private String mobile;

 @Schema(description = "")
    @Min(value = 0, message = "{sort.number}")
    private String page;

 @Schema(description = "")
    @Min(value = 0, message = "{sort.number}")
    private String limit;
}
