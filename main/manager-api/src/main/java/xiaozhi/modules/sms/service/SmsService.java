package xiaozhi.modules.sms.service;

/**
 * 
 *
 * @author zjy
 * @since 2025-05-12
 */
public interface SmsService {

    /**
 * KirimCaptcha
 * @param phone 
 * @param VerificationCode Captcha
     */
    void sendVerificationCodeSms(String phone, String VerificationCode) ;
}
