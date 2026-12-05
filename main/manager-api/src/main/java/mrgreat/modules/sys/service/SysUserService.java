package mrgreat.modules.sys.service;

import mrgreat.common.page.PageData;
import mrgreat.common.service.BaseService;
import mrgreat.modules.sys.dto.AdminPageUserDTO;
import mrgreat.modules.sys.dto.PasswordDTO;
import mrgreat.modules.sys.dto.SysUserDTO;
import mrgreat.modules.sys.entity.SysUserEntity;
import mrgreat.modules.sys.vo.AdminPageUserVO;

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
