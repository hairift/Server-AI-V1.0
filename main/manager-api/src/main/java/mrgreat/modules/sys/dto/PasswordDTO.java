package mrgreat.modules.sys.dto;

import java.io.Serializable;

import io.swagger.v3.oas.annotations.media.Schema;
import jakarta.validation.constraints.NotBlank;
import lombok.Data;

/**
 * UbahKata Sandi
 */
@Data
@Schema(description = "UbahKata Sandi")
public class PasswordDTO implements Serializable {

 @Schema(description = "Kata Sandi")
    @NotBlank(message = "{sysuser.password.require}")
    private String password;

 @Schema(description = "Kata Sandi")
    @NotBlank(message = "{sysuser.password.require}")
    private String newPassword;

}