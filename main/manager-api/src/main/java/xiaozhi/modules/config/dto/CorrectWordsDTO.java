package xiaozhi.modules.config.dto;

import io.swagger.v3.oas.annotations.media.Schema;
import jakarta.validation.constraints.NotBlank;
import lombok.Data;

@Data
@Schema(description = "AmbilAgen AIDTO")
public class CorrectWordsDTO {

 @NotBlank(message = "PerangkatMACAlamattidak boleh kosong")
 @Schema(description = "PerangkatMACAlamat")
    private String macAddress;
}
