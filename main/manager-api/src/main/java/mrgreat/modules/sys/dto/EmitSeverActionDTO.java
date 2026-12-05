package mrgreat.modules.sys.dto;

import io.swagger.v3.oas.annotations.media.Schema;
import jakarta.validation.constraints.NotEmpty;
import jakarta.validation.constraints.NotNull;
import lombok.AllArgsConstructor;
import lombok.Data;
import lombok.NoArgsConstructor;
import mrgreat.modules.sys.enums.ServerActionEnum;

/**
 * KirimpythonDTO
 */
@Data
@NoArgsConstructor
@AllArgsConstructor
public class EmitSeverActionDTO
{
 @Schema(description = "wsAlamat")
 @NotEmpty(message = "wsAlamattidak boleh kosong")
    private String targetWs;

 @Schema(description = "")
 @NotNull(message = "tidak boleh kosong")
    private ServerActionEnum action;
}
