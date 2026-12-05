package mrgreat.common.utils;

import org.apache.commons.lang3.StringUtils;
import mrgreat.common.constant.Constant;
import mrgreat.common.exception.ErrorCode;
import mrgreat.common.exception.RenException;
import mrgreat.modules.security.service.CaptchaService;
import mrgreat.modules.sys.service.SysParamsService;

/**
 * SM2CaptchaVerifikasi
 * SM2, CaptchaVerifikasi
 */
public class Sm2DecryptUtil {

    /**
 * Captcha
     */
    private static final int CAPTCHA_LENGTH = 5;

    /**
 * SM2, CaptchaVerifikasi
     * 
 * @param encryptedPassword SM2Kata Sandi
 * @param captchaId CaptchaID
 * @param captchaService Captcha
 * @param sysParamsService Parameter
 * @return Kata Sandi
     */
    public static String decryptAndValidateCaptcha(String encryptedPassword, String captchaId,
            CaptchaService captchaService, SysParamsService sysParamsService) {
 // AmbilSM2
        String privateKeyStr = sysParamsService.getValue(Constant.SM2_PRIVATE_KEY, true);
        if (StringUtils.isBlank(privateKeyStr)) {
            throw new RenException(ErrorCode.SM2_KEY_NOT_CONFIGURED);
        }

 // SM2Kata Sandi
        String decryptedContent;
        try {
            decryptedContent = SM2Utils.decrypt(privateKeyStr, encryptedPassword);
        } catch (Exception e) {
            throw new RenException(ErrorCode.SM2_DECRYPT_ERROR);
        }

 // CaptchaKata Sandi: 5Captcha, Kata Sandi
        if (decryptedContent.length() > CAPTCHA_LENGTH) {
            String embeddedCaptcha = decryptedContent.substring(0, CAPTCHA_LENGTH);
            String actualPassword = decryptedContent.substring(CAPTCHA_LENGTH);

            boolean embeddedCaptchaValid = captchaService.validate(captchaId, embeddedCaptcha, true);
            if (!embeddedCaptchaValid) {
                throw new RenException(ErrorCode.SMS_CAPTCHA_ERROR);
            }

            return actualPassword;
        } else if (decryptedContent.length() > 0) {
            throw new RenException(ErrorCode.SMS_CAPTCHA_ERROR);
        } else {
            throw new RenException(ErrorCode.SM2_DECRYPT_ERROR);
        }
    }
}