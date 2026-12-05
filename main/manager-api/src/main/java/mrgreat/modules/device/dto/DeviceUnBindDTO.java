package mrgreat.modules.device.dto;

import java.io.Serializable;

import io.swagger.v3.oas.annotations.media.Schema;
import jakarta.validation.constraints.NotBlank;
import lombok.Data;

/**
 * Perangkat
 */
@Data
@Schema(description = "Perangkat")
public class DeviceUnBindDTO implements Serializable {

 @Schema(description = "PerangkatID")
 @NotBlank(message = "PerangkatIDtidak boleh kosong")
    private String deviceId;

}