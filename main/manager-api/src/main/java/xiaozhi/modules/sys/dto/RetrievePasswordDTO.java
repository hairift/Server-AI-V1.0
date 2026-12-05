package xiaozhi.modules.sys.dto;

import io.swagger.v3.oas.annotations.media.Schema;
import jakarta.validation.constraints.NotBlank;
import lombok.Data;

import java.io.Serializable;

/**
 * Kata SandiDTO
 */
@Data
@Schema(description = "Kata Sandi")
public class RetrievePasswordDTO implements Serializable {

 @Schema(description = "")
    @NotBlank(message = "{sysuser.password.require}")
    private String phone;

 @Schema(description = "Captcha")
    @NotBlank(message = "{sysuser.password.require}")
    private String code;

 @Schema(description = "Kata Sandi")
    @NotBlank(message = "{sysuser.password.require}")
    private String password;

 @Schema(description = "CaptchaID")
    @NotBlank(message = "{sysuser.uuid.require}")
    private String captchaId;



}