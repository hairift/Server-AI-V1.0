package xiaozhi.modules.sys.service;

import xiaozhi.common.page.PageData;
import xiaozhi.common.service.BaseService;
import xiaozhi.modules.sys.dto.AdminPageUserDTO;
import xiaozhi.modules.sys.dto.PasswordDTO;
import xiaozhi.modules.sys.dto.SysUserDTO;
import xiaozhi.modules.sys.entity.SysUserEntity;
import xiaozhi.modules.sys.vo.AdminPageUserVO;

/**
 * Pengguna
 */
public interface SysUserService extends BaseService<SysUserEntity> {

    SysUserDTO getByUsername(String username);

    SysUserDTO getByUserId(Long userId);

    void save(SysUserDTO dto);

    /**
 * HapusPengguna, DataPerangkatAgen AI
     * 
     * @param ids
     */
    void deleteById(Long ids);

    /**
 * VerifikasiUbahKata Sandi
     * 
 * @param userId Penggunaid
 * @param passwordDTO VerifikasiKata SandiParameter
     */
    void changePassword(Long userId, PasswordDTO passwordDTO);

    /**
 * UbahKata Sandi, Verifikasi
     * 
 * @param userId Penggunaid
 * @param password Kata Sandi
     */
    void changePasswordDirectly(Long userId, String password);

    /**
 * Kata Sandi
     * 
 * @param userId Penggunaid
 * @return Kata Sandi
     */
    String resetPassword(Long userId);

    /**
 * Pengguna
     * 
 * @param dto Parameter
 * @return PenggunaDaftarData
     */
    PageData<AdminPageUserVO> page(AdminPageUserDTO dto);

    /**
 * UbahPenggunaStatus
     * 
 * @param status PenggunaStatus
 * @param userIds PenggunaID
     */
    void changeStatus(Integer status, String[] userIds);

    /**
 * AmbilPenggunaDaftar
     * 
 * @return PenggunaDaftar
     */
    boolean getAllowUserRegister();
}
