package xiaozhi.modules.security.service;

import java.io.IOException;

import jakarta.servlet.http.HttpServletResponse;

/**
 * Captcha
 * Copyright (c) All rights reserved.
 * Website: https://www.renren.io
 */
public interface CaptchaService {

    /**
 * Captcha
     */
    void create(HttpServletResponse response, String uuid) throws IOException;

    /**
 * Captcha
     * 
     * @param uuid   uuid
 * @param code Captcha
 * @param delete HapusCaptcha
 * @return true: Berhasil false: Gagal
     */
    boolean validate(String uuid, String code, Boolean delete);

    /**
 * KirimCaptcha
     * 
 * @param phone 
     */
    void sendSMSValidateCode(String phone);

    /**
 * VerifikasiCaptcha
     * 
 * @param phone 
 * @param code Captcha
 * @param delete HapusCaptcha
 * @return true: Berhasil false: Gagal
     */
    boolean validateSMSValidateCode(String phone, String code, Boolean delete);
}
