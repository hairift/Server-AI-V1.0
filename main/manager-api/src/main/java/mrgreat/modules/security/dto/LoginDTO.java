package mrgreat.modules.security.dto;

import java.io.Serializable;

import io.swagger.v3.oas.annotations.media.Schema;
import jakarta.validation.constraints.NotBlank;
import lombok.Data;

/**
 * Masuk
 */
@Data
@Schema(description = "Masuk")
public class LoginDTO implements Serializable {

 @Schema(description = "")
    @NotBlank(message = "{sysuser.username.require}")
    private String username;

 @Schema(description = "Kata Sandi")
    @NotBlank(message = "{sysuser.password.require}")
    private String password;

 @Schema(description = "Captcha")
    private String mobileCaptcha;

 @Schema(description = "")
    @NotBlank(message = "{sysuser.uuid.require}")
    private String captchaId;

}