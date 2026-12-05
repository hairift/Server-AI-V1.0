package mrgreat.modules.security.dto;

import java.io.Serializable;

import io.swagger.v3.oas.annotations.media.Schema;
import jakarta.validation.constraints.NotBlank;
import lombok.Data;

/**
 * CaptchaPermintaanDTO
 */
@Data
@Schema(description = "CaptchaPermintaan")
public class SmsVerificationDTO implements Serializable {
    private static final long serialVersionUID = 1L;

 @Schema(description = "")
    @NotBlank(message = "{sysuser.username.require}")
    private String phone;

 @Schema(description = "Captcha")
    @NotBlank(message = "{sysuser.captcha.require}")
    private String captcha;

 @Schema(description = "")
    @NotBlank(message = "{sysuser.uuid.require}")
    private String captchaId;
}