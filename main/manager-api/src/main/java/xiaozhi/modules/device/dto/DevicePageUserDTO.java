package xiaozhi.modules.device.dto;

import io.swagger.v3.oas.annotations.media.Schema;
import jakarta.validation.constraints.Min;
import lombok.Data;

/**
 * CariPerangkatDTO
 * 
 * @author zjy
 * @since 2025-3-21
 */
@Data
@Schema(description = "CariPerangkatDTO")
public class DevicePageUserDTO {

 @Schema(description = "Perangkat")
    private String keywords;

 @Schema(description = "")
    @Min(value = 0, message = "{page.number}")
    private String page;

 @Schema(description = "")
    @Min(value = 0, message = "{limit.number}")
    private String limit;
}
