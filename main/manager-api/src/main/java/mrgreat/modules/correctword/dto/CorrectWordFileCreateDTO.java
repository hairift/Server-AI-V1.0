package mrgreat.modules.correctword.dto;

import java.util.List;

import io.swagger.v3.oas.annotations.media.Schema;
import jakarta.validation.constraints.NotBlank;
import jakarta.validation.constraints.NotEmpty;
import lombok.Data;

@Data
@Schema(description = "BuatBerkasDTO")
public class CorrectWordFileCreateDTO {

 @NotBlank(message = "Berkastidak boleh kosong")
 @Schema(description = "Berkas")
    private String fileName;

 @NotEmpty(message = "tidak boleh kosong")
 @Schema(description = ", Format: |")
    private List<String> content;

 @Schema(description = "Berkas(), 1MB")
    private Long fileSize;
}
