package xiaozhi.modules.device.dto;

import io.swagger.v3.oas.annotations.media.Schema;
import jakarta.validation.constraints.NotBlank;
import lombok.Data;

@Data
@Schema(description = "PerbaruiPerangkat")
public class DeviceAddressBookAliasDTO {

 @NotBlank(message = "MACAlamattidak boleh kosong")
 @Schema(description = "PerangkatMACAlamat")
    private String macAddress;

 @NotBlank(message = "MACAlamattidak boleh kosong")
 @Schema(description = "PerangkatMACAlamat")
    private String targetMac;

 @Schema(description = "")
    private String alias;
}