package xiaozhi.common.xss;

import java.util.Collections;
import java.util.List;

import org.springframework.boot.context.properties.ConfigurationProperties;

import lombok.Data;

/**
 * XSS Konfigurasi
 * Copyright (c) All rights reserved.
 * Website: https://www.renren.io
 */
@Data
@ConfigurationProperties(prefix = "renren.xss")
public class XssProperties {
    /**
 * Aktifkan XSS
     */
    private boolean enabled;
    /**
 * URLDaftar
     */
    private List<String> excludeUrls = Collections.emptyList();
}
