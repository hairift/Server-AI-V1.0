package mrgreat.modules.device.service;

import java.util.Date;
import java.util.List;
import java.util.Map;

import mrgreat.common.page.PageData;
import mrgreat.common.service.BaseService;
import mrgreat.modules.device.dto.DeviceManualAddDTO;
import mrgreat.modules.device.dto.DevicePageUserDTO;
import mrgreat.modules.device.dto.DeviceReportReqDTO;
import mrgreat.modules.device.dto.DeviceReportRespDTO;
import mrgreat.modules.device.entity.DeviceEntity;
import mrgreat.modules.device.vo.UserShowDeviceListVO;

public interface DeviceService extends BaseService<DeviceEntity> {
    /**
 * AmbilPerangkatData
     */
    String getDeviceOnlineData(String agentId);

    /**
 * Perangkat
     */
    DeviceReportRespDTO checkDeviceActive(String macAddress, String clientId,
            DeviceReportReqDTO deviceReport);

    /**
 * AmbilPenggunaAgen AIPerangkatDaftar, 
     */
    List<DeviceEntity> getUserDevices(Long userId, String agentId);

    /**
 * AmbilPenggunaAgen AIPerangkatDaftar(Proses), 
     */
    List<UserShowDeviceListVO> getUserDeviceList(Long userId, String agentId);

    /**
 * Perangkat
     */
    void unbindDevice(Long userId, String deviceId);

    /**
 * Perangkat
     */
    Boolean deviceActivation(String agentId, String activationCode);

    /**
 * HapusPenggunaPerangkat
     * 
 * @param userId Penggunaid
     */
    void deleteByUserId(Long userId);

    /**
 * HapusAgen AIPerangkat
     * 
 * @param agentId Agen AIid
     */
    void deleteByAgentId(String agentId);

    /**
 * AmbilPenggunaPerangkat
     * 
 * @param userId Penggunaid
 * @return Perangkat
     */
    Long selectCountByUserId(Long userId);

    /**
 * AmbilPerangkat
     *
 * @param dto Parameter
 * @return PenggunaDaftarData
     */
    PageData<UserShowDeviceListVO> page(DevicePageUserDTO dto);

    /**
 * MACAlamatAmbilPerangkat
     * 
 * @param macAddress MACAlamat
 * @return Perangkat
     */
    DeviceEntity getDeviceByMacAddress(String macAddress);

    /**
 * MACAlamatAmbilMasukPenggunaPerangkat
     * <p>
 * Perangkattidak ditemukanPenggunanull, . 
     *
 * @param macAddress MACAlamat
 * @return PenggunaPerangkat, tidak ditemukanIzinnull
     */
    DeviceEntity getOwnedDeviceByMacAddress(String macAddress);

    /**
 * PerangkatIDAmbil
     * 
 * @param deviceId PerangkatID
 * @return 
     */
    String geCodeByDeviceId(String deviceId);

    /**
 * AmbilAgen AIPerangkatKoneksiWaktu
     * 
 * @param agentId Agen AIid
 * @return PerangkatKoneksiWaktu
     */
    Date getLatestLastConnectionTime(String agentId);

    /**
 * Perangkat
     */
    void manualAddDevice(Long userId, DeviceManualAddDTO dto);

    /**
 * PerbaruiPerangkatKoneksi
     */
    void updateDeviceConnectionInfo(String agentId, String deviceId, String appVersion);

    /**
 * WebSocketAutentikasitoken
     *
 * @param clientId KlienID
 * @param username Pengguna(deviceId)
 * @return Autentikasitoken
 * @throws Exception tokenPengecualian
     */
    String generateWebSocketToken(String clientId, String username) throws Exception;

    /**
 * MACAlamatPerangkat
     *
 * @param macAddress MACAlamat
 * @param userId PenggunaID
 * @return PerangkatDaftar
     */
    List<DeviceEntity> searchDevicesByMacAddress(String macAddress, Long userId);

    /**
 * AmbilPerangkatDaftar
     */
    Object getDeviceTools(String deviceId);

    /**
 * Perangkat
     */
    Object callDeviceTool(String deviceId, String toolName, Map<String, Object> arguments);

    }