package xiaozhi.modules.device.dto;

import io.swagger.v3.oas.annotations.media.Schema;
import jakarta.validation.constraints.NotBlank;
import lombok.Data;

@Data
@Schema(description = "PerbaruiPerangkatIzin")
public class DeviceAddressBookPermissionDTO {

 @NotBlank(message = "MACAlamattidak boleh kosong")
 @Schema(description = "PerangkatMACAlamat")
    private String macAddress;

 @NotBlank(message = "MACAlamattidak boleh kosong")
 @Schema(description = "PerangkatMACAlamat")
    private String targetMac;

 @Schema(description = "Izin")
    private Boolean hasPermission;
}