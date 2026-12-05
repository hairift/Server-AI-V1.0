package xiaozhi.modules.config.dto;

import java.util.Map;

import io.swagger.v3.oas.annotations.media.Schema;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotNull;
import lombok.Data;

@Data
@Schema(description = "AmbilAgen AIKonfigurasi ModelDTO")
public class AgentModelsDTO {

 @NotBlank(message = "PerangkatMACAlamattidak boleh kosong")
 @Schema(description = "PerangkatMACAlamat")
    private String macAddress;

 @NotBlank(message = "KlienIDtidak boleh kosong")
 @Schema(description = "KlienID")
    private String clientId;

 @NotNull(message = "Klientidak boleh kosong")
 @Schema(description = "Klien")
    private Map<String, String> selectedModule;
}