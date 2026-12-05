package xiaozhi.modules.device.service;

import java.util.List;
import java.util.Map;

import xiaozhi.modules.device.entity.DeviceAddressBookEntity;

public interface DeviceAddressBookService {

    /**
 * AmbilPerangkatDaftar
     */
    List<DeviceAddressBookEntity> getAddressBookList(String macAddress);

    /**
 * AmbilPerangkat(Cache)
     */
    Map<String, Map<String, String>> getAllAddressBooks();

    /**
 * Perbarui
     */
    void updateAlias(String macAddress, String targetMac, String alias);

    /**
 * PerbaruiIzin
     */
    void updatePermission(String macAddress, String targetMac, Boolean hasPermission);

    /**
 * Perbarui
     */
    void saveOrUpdate(String macAddress, String targetMac, String alias, Boolean hasPermission);

    /**
 * Cache
     */
    void refreshCache();

    /**
 * 
 * @param callerMac MACAlamat
 * @param nickname 
 * @param isAnswer (Izin)
     */
    Map<String, Object> callByNickname(String callerMac, String nickname, boolean isAnswer);

    /**
 * HapusPerangkat
     */
    void deleteByMacAddresses(List<String> macAddresses);
}