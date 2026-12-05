package xiaozhi.modules.sys.service;


import java.util.function.Consumer;

/**
 * Pengguna, Pengguna
 * PenggunaPerangkat, PenggunaAmbilPerangkat, PerangkatAmbilPerangkatPengguna
 * @author zjy
 * @since 2025-4-2
 */
public interface SysUserUtilService {
    /**
 * Pengguna
 * @param userId Penggunaid
 * @param setter 
     */
    void assignUsername( Long userId, Consumer<String> setter);
}
