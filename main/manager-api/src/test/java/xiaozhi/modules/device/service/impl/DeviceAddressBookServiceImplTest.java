package xiaozhi.modules.device.service.impl;

import static org.junit.jupiter.api.Assertions.assertDoesNotThrow;
import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertNotEquals;
import static org.junit.jupiter.api.Assertions.assertNotNull;
import static org.junit.jupiter.api.Assertions.assertTrue;
import static org.mockito.ArgumentMatchers.any;
import static org.mockito.ArgumentMatchers.anyInt;
import static org.mockito.ArgumentMatchers.anyString;
import static org.mockito.ArgumentMatchers.eq;
import static org.mockito.Mockito.mock;
import static org.mockito.Mockito.mockStatic;
import static org.mockito.Mockito.never;
import static org.mockito.Mockito.verify;
import static org.mockito.Mockito.when;

import java.util.Date;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.concurrent.atomic.AtomicReference;

import org.apache.ibatis.exceptions.TooManyResultsException;
import org.junit.jupiter.api.Test;
import org.mockito.ArgumentCaptor;
import org.mockito.MockedStatic;

import xiaozhi.common.constant.Constant;
import xiaozhi.common.redis.RedisKeys;
import xiaozhi.common.redis.RedisUtils;
import xiaozhi.modules.device.dao.DeviceAddressBookDao;
import xiaozhi.modules.device.entity.DeviceAddressBookEntity;
import xiaozhi.modules.device.entity.DeviceEntity;
import xiaozhi.modules.device.service.DeviceService;
import xiaozhi.modules.sys.service.SysParamsService;

class DeviceAddressBookServiceImplTest {

    private static final String MAC = "00:11:22:33:44:55";
    private static final String OTHER_MAC = "00:11:22:33:44:66";
    private static final String THIRD_MAC = "00:11:22:33:44:77";
 // MAC , ""
    private static final String HEX_MAC = "00:11:22:33:44:ab";

    @Test
    void newEntryUsesTheDedicatedAddressBookInsertMapping() {
        DeviceAddressBookDao addressBookDao = mock(DeviceAddressBookDao.class);
        RedisUtils redisUtils = mock(RedisUtils.class);
        DeviceService deviceService = mock(DeviceService.class);
        SysParamsService sysParamsService = mock(SysParamsService.class);
        DeviceAddressBookServiceImpl service = new DeviceAddressBookServiceImpl(
                addressBookDao, redisUtils, deviceService, sysParamsService);
        when(addressBookDao.selectOne(any())).thenReturn(null);
        when(addressBookDao.selectList(null)).thenReturn(List.of());

        service.saveOrUpdate(MAC, OTHER_MAC, "living-room", true);

        ArgumentCaptor<DeviceAddressBookEntity> entityCaptor = ArgumentCaptor.forClass(DeviceAddressBookEntity.class);
        verify(addressBookDao).insertAddressBook(entityCaptor.capture());
        DeviceAddressBookEntity entity = entityCaptor.getValue();
        assertEquals(MAC, entity.getMacAddress());
        assertEquals(OTHER_MAC, entity.getTargetMac());
        assertEquals("living-room", entity.getAlias());
        assertTrue(entity.getHasPermission());
        verify(addressBookDao, never()).insert(any(DeviceAddressBookEntity.class));
    }

    @Test
    void blankAliasOnUnregisteredTargetFallsBackToMacSuffix() {
        DeviceAddressBookDao addressBookDao = mock(DeviceAddressBookDao.class);
        RedisUtils redisUtils = mock(RedisUtils.class);
        DeviceService deviceService = mock(DeviceService.class);
        SysParamsService sysParamsService = mock(SysParamsService.class);
        DeviceAddressBookServiceImpl service = new DeviceAddressBookServiceImpl(
                addressBookDao, redisUtils, deviceService, sysParamsService);
        when(addressBookDao.selectOne(any())).thenReturn(null);
        when(addressBookDao.selectList(null)).thenReturn(List.of());
        when(deviceService.getOwnedDeviceByMacAddress(anyString())).thenReturn(null);

        service.saveOrUpdate(MAC, OTHER_MAC, null, true);

        ArgumentCaptor<DeviceAddressBookEntity> entityCaptor = ArgumentCaptor.forClass(DeviceAddressBookEntity.class);
        verify(addressBookDao).insertAddressBook(entityCaptor.capture());
        DeviceAddressBookEntity entity = entityCaptor.getValue();
        assertNotNull(entity.getAlias());
 assertEquals("66Perangkat", entity.getAlias());
        assertTrue(entity.getHasPermission());
        verify(deviceService, never()).getOwnedDeviceByMacAddress(anyString());
    }

    @Test
    void blankAliasOnAnotherDeviceFallsBackToMacSuffixWithoutAskingTheDeviceTable() {
        DeviceAddressBookDao addressBookDao = mock(DeviceAddressBookDao.class);
        RedisUtils redisUtils = mock(RedisUtils.class);
        DeviceService deviceService = mock(DeviceService.class);
        SysParamsService sysParamsService = mock(SysParamsService.class);
        DeviceAddressBookServiceImpl service = new DeviceAddressBookServiceImpl(
                addressBookDao, redisUtils, deviceService, sysParamsService);
        when(addressBookDao.selectOne(any())).thenReturn(null);
        when(addressBookDao.selectList(null)).thenReturn(List.of());
        DeviceEntity registered = new DeviceEntity();
        registered.setMacAddress(OTHER_MAC);
        registered.setAlias(null);
        when(deviceService.getDeviceByMacAddress(OTHER_MAC)).thenReturn(registered);
        when(deviceService.getOwnedDeviceByMacAddress(OTHER_MAC)).thenReturn(registered);

        service.saveOrUpdate(MAC, OTHER_MAC, null, true);

        ArgumentCaptor<DeviceAddressBookEntity> entityCaptor = ArgumentCaptor.forClass(DeviceAddressBookEntity.class);
        verify(addressBookDao).insertAddressBook(entityCaptor.capture());
 assertEquals("66Perangkat", entityCaptor.getValue().getAlias(),
 "Perangkat, Cache, ");
        verify(deviceService, never()).getDeviceByMacAddress(anyString());
        verify(deviceService, never()).getOwnedDeviceByMacAddress(anyString());
    }

    @Test
    void blankAliasOnRegisteredTargetDoesNotTakeOverTheirNickname() {
        DeviceAddressBookDao addressBookDao = mock(DeviceAddressBookDao.class);
        RedisUtils redisUtils = mock(RedisUtils.class);
        DeviceService deviceService = mock(DeviceService.class);
        SysParamsService sysParamsService = mock(SysParamsService.class);
        DeviceAddressBookServiceImpl service = new DeviceAddressBookServiceImpl(
                addressBookDao, redisUtils, deviceService, sysParamsService);
        when(addressBookDao.selectOne(any())).thenReturn(null);
        when(addressBookDao.selectList(null)).thenReturn(List.of());
        DeviceEntity theirs = new DeviceEntity();
        theirs.setMacAddress(OTHER_MAC);
 theirs.setAlias("");
        when(deviceService.getDeviceByMacAddress(OTHER_MAC)).thenReturn(theirs);
        when(deviceService.getOwnedDeviceByMacAddress(OTHER_MAC)).thenReturn(theirs);

        service.saveOrUpdate(MAC, OTHER_MAC, null, true);

        ArgumentCaptor<DeviceAddressBookEntity> entityCaptor = ArgumentCaptor.forClass(DeviceAddressBookEntity.class);
        verify(addressBookDao).insertAddressBook(entityCaptor.capture());
 assertEquals("66Perangkat", entityCaptor.getValue().getAlias(),
 "Konsol Web MrGreatPerangkat");
        verify(deviceService, never()).getDeviceByMacAddress(anyString());
        verify(deviceService, never()).getOwnedDeviceByMacAddress(anyString());
    }

    @Test
    void blankAliasOnOwnDeviceUsesTheNameFromItsOwnDeviceRow() {
        DeviceAddressBookDao addressBookDao = mock(DeviceAddressBookDao.class);
        RedisUtils redisUtils = mock(RedisUtils.class);
        DeviceService deviceService = mock(DeviceService.class);
        SysParamsService sysParamsService = mock(SysParamsService.class);
        DeviceAddressBookServiceImpl service = new DeviceAddressBookServiceImpl(
                addressBookDao, redisUtils, deviceService, sysParamsService);
        when(addressBookDao.selectOne(any())).thenReturn(null);
        when(addressBookDao.selectList(null)).thenReturn(List.of());
        DeviceEntity mine = new DeviceEntity();
        mine.setMacAddress(MAC);
 mine.setAlias("");
        when(deviceService.getOwnedDeviceByMacAddress(MAC)).thenReturn(mine);

        service.saveOrUpdate(MAC, MAC, null, true);

        ArgumentCaptor<DeviceAddressBookEntity> entityCaptor = ArgumentCaptor.forClass(DeviceAddressBookEntity.class);
        verify(addressBookDao).insertAddressBook(entityCaptor.capture());
 assertEquals("", entityCaptor.getValue().getAlias(),
 "Perangkat, Perangkat");
    }

    @Test
    void ownDeviceWithoutAliasInDeviceTableFallsBackToMacSuffix() {
        DeviceAddressBookDao addressBookDao = mock(DeviceAddressBookDao.class);
        RedisUtils redisUtils = mock(RedisUtils.class);
        DeviceService deviceService = mock(DeviceService.class);
        SysParamsService sysParamsService = mock(SysParamsService.class);
        DeviceAddressBookServiceImpl service = new DeviceAddressBookServiceImpl(
                addressBookDao, redisUtils, deviceService, sysParamsService);
        when(addressBookDao.selectOne(any())).thenReturn(null);
        when(addressBookDao.selectList(null)).thenReturn(List.of());
        DeviceEntity mine = new DeviceEntity();
        mine.setMacAddress(MAC);
        mine.setAlias(null);
        when(deviceService.getOwnedDeviceByMacAddress(MAC)).thenReturn(mine);

        service.saveOrUpdate(MAC, MAC, null, true);

        ArgumentCaptor<DeviceAddressBookEntity> entityCaptor = ArgumentCaptor.forClass(DeviceAddressBookEntity.class);
        verify(addressBookDao).insertAddressBook(entityCaptor.capture());
 assertEquals("55Perangkat", entityCaptor.getValue().getAlias(),
 "PerangkatPerangkat, Cache");
    }

    @Test
    void duplicateDeviceRowsDifferingOnlyInCaseDoNotBreakNaming() {
        DeviceAddressBookDao addressBookDao = mock(DeviceAddressBookDao.class);
        RedisUtils redisUtils = mock(RedisUtils.class);
        DeviceService deviceService = mock(DeviceService.class);
        SysParamsService sysParamsService = mock(SysParamsService.class);
        DeviceAddressBookServiceImpl service = new DeviceAddressBookServiceImpl(
                addressBookDao, redisUtils, deviceService, sysParamsService);
        when(addressBookDao.selectOne(any())).thenReturn(null);
        when(addressBookDao.selectList(null)).thenReturn(List.of());
 // Perangkat MAC , Pengecualian
        when(deviceService.getDeviceByMacAddress(anyString()))
 .thenThrow(new TooManyResultsException("selectOne Data"));
        DeviceEntity first = new DeviceEntity();
        first.setMacAddress(MAC);
 first.setAlias("");
        when(deviceService.getOwnedDeviceByMacAddress(MAC)).thenReturn(first);

        assertDoesNotThrow(() -> service.saveOrUpdate(MAC, MAC, null, true),
 " MAC , ");

        ArgumentCaptor<DeviceAddressBookEntity> entityCaptor = ArgumentCaptor.forClass(DeviceAddressBookEntity.class);
        verify(addressBookDao).insertAddressBook(entityCaptor.capture());
 assertEquals("", entityCaptor.getValue().getAlias(),
 " id ");
    }

    @Test
    void ownDeviceIsRecognizedWhateverCaseTheAddressIsWrittenIn() {
        DeviceAddressBookDao addressBookDao = mock(DeviceAddressBookDao.class);
        RedisUtils redisUtils = mock(RedisUtils.class);
        DeviceService deviceService = mock(DeviceService.class);
        SysParamsService sysParamsService = mock(SysParamsService.class);
        DeviceAddressBookServiceImpl service = new DeviceAddressBookServiceImpl(
                addressBookDao, redisUtils, deviceService, sysParamsService);
        when(addressBookDao.selectOne(any())).thenReturn(null);
        when(addressBookDao.selectList(null)).thenReturn(List.of());
        DeviceEntity mine = new DeviceEntity();
        mine.setMacAddress(HEX_MAC);
 mine.setAlias("");
        when(deviceService.getOwnedDeviceByMacAddress(HEX_MAC)).thenReturn(mine);

        service.saveOrUpdate(HEX_MAC, HEX_MAC.toUpperCase(), null, true);

        ArgumentCaptor<DeviceAddressBookEntity> entityCaptor = ArgumentCaptor.forClass(DeviceAddressBookEntity.class);
        verify(addressBookDao).insertAddressBook(entityCaptor.capture());
 assertEquals("", entityCaptor.getValue().getAlias(),
 "Alamat, Perangkat");
    }

    @Test
    void explicitAliasIsKeptAsIs() {
        DeviceAddressBookDao addressBookDao = mock(DeviceAddressBookDao.class);
        RedisUtils redisUtils = mock(RedisUtils.class);
        DeviceService deviceService = mock(DeviceService.class);
        SysParamsService sysParamsService = mock(SysParamsService.class);
        DeviceAddressBookServiceImpl service = new DeviceAddressBookServiceImpl(
                addressBookDao, redisUtils, deviceService, sysParamsService);
        when(addressBookDao.selectOne(any())).thenReturn(null);
        when(addressBookDao.selectList(null)).thenReturn(List.of());

 service.saveOrUpdate(MAC, OTHER_MAC, "", true);

        ArgumentCaptor<DeviceAddressBookEntity> entityCaptor = ArgumentCaptor.forClass(DeviceAddressBookEntity.class);
        verify(addressBookDao).insertAddressBook(entityCaptor.capture());
 assertEquals("", entityCaptor.getValue().getAlias(),
 "Perangkat, ");
        verify(deviceService, never()).getDeviceByMacAddress(anyString());
        verify(deviceService, never()).getOwnedDeviceByMacAddress(anyString());
    }

    @Test
    void blankAliasOnUnregisteredTargetDoesNotBlowUp() {
        DeviceAddressBookDao addressBookDao = mock(DeviceAddressBookDao.class);
        RedisUtils redisUtils = mock(RedisUtils.class);
        DeviceService deviceService = mock(DeviceService.class);
        SysParamsService sysParamsService = mock(SysParamsService.class);
        DeviceAddressBookServiceImpl service = new DeviceAddressBookServiceImpl(
                addressBookDao, redisUtils, deviceService, sysParamsService);
        when(addressBookDao.selectOne(any())).thenReturn(null);
        when(addressBookDao.selectList(null)).thenReturn(List.of());
        when(deviceService.getOwnedDeviceByMacAddress(anyString())).thenReturn(null);

        assertDoesNotThrow(() -> service.saveOrUpdate(MAC, OTHER_MAC, null, true),
 "Perangkat, Pengecualian");

        ArgumentCaptor<DeviceAddressBookEntity> entityCaptor = ArgumentCaptor.forClass(DeviceAddressBookEntity.class);
        verify(addressBookDao).insertAddressBook(entityCaptor.capture());
 assertEquals("66Perangkat", entityCaptor.getValue().getAlias());
    }

    @Test
    void refreshCacheKeepsEntriesWhoseAliasWasNeverFilledIn() {
        DeviceAddressBookDao addressBookDao = mock(DeviceAddressBookDao.class);
        RedisUtils redisUtils = mock(RedisUtils.class);
        when(addressBookDao.selectList(null)).thenReturn(List.of(row(MAC, OTHER_MAC, null)));
        DeviceAddressBookServiceImpl service = new DeviceAddressBookServiceImpl(
                addressBookDao, redisUtils, mock(DeviceService.class), mock(SysParamsService.class));

        service.refreshCache();

        Map<String, String> book = cachedBook(service, redisUtils).get(MAC);
 assertNotNull(book, ", Perangkat");
 assertEquals(OTHER_MAC + "|1", book.get("66Perangkat"));
    }

    @Test
    void refreshCacheDisambiguatesTwoEntriesSharingAnAlias() {
        DeviceAddressBookDao addressBookDao = mock(DeviceAddressBookDao.class);
        RedisUtils redisUtils = mock(RedisUtils.class);
        when(addressBookDao.selectList(null)).thenReturn(List.of(
 row(MAC, OTHER_MAC, ""),
 row(MAC, THIRD_MAC, "")));
        DeviceAddressBookServiceImpl service = new DeviceAddressBookServiceImpl(
                addressBookDao, redisUtils, mock(DeviceService.class), mock(SysParamsService.class));

        service.refreshCache();

        Map<String, String> book = cachedBook(service, redisUtils).get(MAC);
 assertEquals(2, book.size(), "Perangkat: " + book);
 assertEquals(OTHER_MAC + "|1", book.get(""));
 assertEquals(THIRD_MAC + "|1", book.get("1"));
    }

    @Test
    void refreshCacheGivesTheSameResultWhateverOrderRowsComeBackIn() {
 DeviceAddressBookEntity first = row(MAC, OTHER_MAC, "");
 DeviceAddressBookEntity second = row(MAC, THIRD_MAC, "");

        Map<String, String> inOrder = refreshAndRead(List.of(first, second));
        Map<String, String> reversed = refreshAndRead(List.of(second, first));

 assertEquals(inOrder, reversed, "DataHasil, Cache");
    }

    /**
 * owner : utf8mb4_0900_ai_ci, 
 * (mac_address, target_mac) , target . 
 * , Cache
     */
    @Test
    void ownersDifferingOnlyInCaseShareOneBook() {
        String upper = HEX_MAC.toUpperCase();
 assertNotEquals(HEX_MAC, upper, "");

        Map<String, Map<String, String>> books = refreshAndReadAll(List.of(
 row(upper, OTHER_MAC, ""),
 row(HEX_MAC, THIRD_MAC, "")));

        Map<String, String> book = books.get(HEX_MAC);
 assertNotNull(book, ": " + books.keySet());
 assertEquals(2, book.size(), "Perangkat, Cache: " + book);
 assertEquals(OTHER_MAC + "|1", book.get(""));
 assertEquals(THIRD_MAC + "|1", book.get("1"));
 assertEquals(1, books.size(), "Alamat: " + books.keySet());
    }

    @Test
    void listAndCacheAgreeWhenOwnersDifferOnlyInCase() {
        String upper = HEX_MAC.toUpperCase();
        DeviceAddressBookDao addressBookDao = mock(DeviceAddressBookDao.class);
        RedisUtils redisUtils = mock(RedisUtils.class);
        when(addressBookDao.getAddressBookList(upper)).thenReturn(new ArrayList<>(List.of(
 row(upper, OTHER_MAC, ""), row(HEX_MAC, THIRD_MAC, ""))));
        when(addressBookDao.selectList(null)).thenReturn(List.of(
 row(upper, OTHER_MAC, ""), row(HEX_MAC, THIRD_MAC, "")));
        DeviceAddressBookServiceImpl service = new DeviceAddressBookServiceImpl(
                addressBookDao, redisUtils, mock(DeviceService.class), mock(SysParamsService.class));

        Map<String, String> shownToConsole = namesByTargetMac(service.getAddressBookList(upper));
        assertEquals(2, shownToConsole.size(),
 ", Perangkat, : " + shownToConsole);

        service.refreshCache();
        Map<String, String> callableNames = new HashMap<>();
        cachedBook(service, redisUtils).get(HEX_MAC)
                .forEach((name, macAndPerm) -> callableNames.put(name, macAndPerm.split("\\|")[0]));

        assertEquals(shownToConsole, callableNames,
 ", Cache, Pengguna, Perangkat");
    }

    @Test
    void nameAssignmentDoesNotDependOnWhichSpellingOfTheOwnerCameBack() {
        String upper = HEX_MAC.toUpperCase();
 Map<String, String> expected = Map.of("", OTHER_MAC + "|1", "1", THIRD_MAC + "|1");

        Map<String, String> lowerFirst = refreshAndRead(HEX_MAC, List.of(
 row(HEX_MAC, OTHER_MAC, ""), row(upper, THIRD_MAC, "")));
        Map<String, String> upperFirst = refreshAndRead(HEX_MAC, List.of(
 row(upper, THIRD_MAC, ""), row(HEX_MAC, OTHER_MAC, "")));

        assertEquals(expected, lowerFirst,
 ", ");
 assertEquals(expected, upperFirst, "Hasil: " + upperFirst);
    }

    @SuppressWarnings("unchecked")
    private Map<String, Map<String, String>> refreshAndReadAll(List<DeviceAddressBookEntity> rows) {
        DeviceAddressBookDao addressBookDao = mock(DeviceAddressBookDao.class);
        RedisUtils redisUtils = mock(RedisUtils.class);
        when(addressBookDao.selectList(null)).thenReturn(rows);
        DeviceAddressBookServiceImpl service = new DeviceAddressBookServiceImpl(
                addressBookDao, redisUtils, mock(DeviceService.class), mock(SysParamsService.class));

        service.refreshCache();

        return cachedBook(service, redisUtils);
    }

    private Map<String, String> refreshAndRead(List<DeviceAddressBookEntity> rows) {
        return refreshAndRead(MAC, rows);
    }

    private Map<String, String> refreshAndRead(String owner, List<DeviceAddressBookEntity> rows) {
        return refreshAndReadAll(rows).get(owner);
    }

    @SuppressWarnings("unchecked")
    private Map<String, Map<String, String>> cachedBook(DeviceAddressBookServiceImpl service, RedisUtils redisUtils) {
        ArgumentCaptor<Object> captor = ArgumentCaptor.forClass(Object.class);
        verify(redisUtils).set(eq(RedisKeys.getAddressBookKey()), captor.capture());
        return (Map<String, Map<String, String>>) captor.getValue();
    }

    private DeviceAddressBookEntity row(String macAddress, String targetMac, String alias) {
        return row(macAddress, targetMac, alias, Boolean.TRUE);
    }

    private DeviceAddressBookEntity row(String macAddress, String targetMac, String alias, Boolean hasPermission) {
        DeviceAddressBookEntity entity = new DeviceAddressBookEntity();
        entity.setMacAddress(macAddress);
        entity.setTargetMac(targetMac);
        entity.setAlias(alias);
        entity.setHasPermission(hasPermission);
        return entity;
    }

    @Test
    void listAndCacheHandOutTheSameNameForCollidingEntries() {
        DeviceAddressBookDao addressBookDao = mock(DeviceAddressBookDao.class);
        RedisUtils redisUtils = mock(RedisUtils.class);
 // DAO : , 
 // Daftar, MyBatis , , 
        when(addressBookDao.getAddressBookList(MAC)).thenReturn(
 new ArrayList<>(List.of(row(MAC, OTHER_MAC, ""), row(MAC, THIRD_MAC, ""))));
        when(addressBookDao.selectList(null)).thenReturn(List.of(
 row(MAC, OTHER_MAC, ""), row(MAC, THIRD_MAC, "")));
        DeviceAddressBookServiceImpl service = new DeviceAddressBookServiceImpl(
                addressBookDao, redisUtils, mock(DeviceService.class), mock(SysParamsService.class));

        Map<String, String> shownToConsole = namesByTargetMac(service.getAddressBookList(MAC));
        service.refreshCache();
        Map<String, String> callableNames = new HashMap<>();
        cachedBook(service, redisUtils).get(MAC)
                .forEach((name, macAndPerm) -> callableNames.put(name, macAndPerm.split("\\|")[0]));

        assertEquals(callableNames, shownToConsole,
 "Cache, Pengguna, Perangkat");
    }

    @Test
    void theCallableEntryKeepsThePlainNameWhenTwoCollide() {
        DeviceAddressBookDao addressBookDao = mock(DeviceAddressBookDao.class);
        RedisUtils redisUtils = mock(RedisUtils.class);
 // OTHER_MAC target_mac , Izin
        when(addressBookDao.selectList(null)).thenReturn(List.of(
 row(MAC, OTHER_MAC, "", Boolean.FALSE),
 row(MAC, THIRD_MAC, "", Boolean.TRUE)));
        DeviceAddressBookServiceImpl service = new DeviceAddressBookServiceImpl(
                addressBookDao, redisUtils, mock(DeviceService.class), mock(SysParamsService.class));

        service.refreshCache();

        Map<String, String> book = cachedBook(service, redisUtils).get(MAC);
 assertEquals(THIRD_MAC + "|1", book.get(""),
 ", Pengguna, Izin");
 assertEquals(OTHER_MAC + "|0", book.get("1"));
    }

    @Test
    void listFillsInBlankAliasesSoTheConsoleShowsWhatCanBeCalled() {
        DeviceAddressBookDao addressBookDao = mock(DeviceAddressBookDao.class);
        RedisUtils redisUtils = mock(RedisUtils.class);
        when(addressBookDao.getAddressBookList(MAC)).thenReturn(new ArrayList<>(List.of(row(MAC, OTHER_MAC, null))));
        DeviceAddressBookServiceImpl service = new DeviceAddressBookServiceImpl(
                addressBookDao, redisUtils, mock(DeviceService.class), mock(SysParamsService.class));

        List<DeviceAddressBookEntity> rows = service.getAddressBookList(MAC);

 assertEquals("66Perangkat", rows.get(0).getAlias(),
 "Perangkat, PenggunaCatatan");
    }

    @Test
    void anUppercaseMacGetsTheSameNameWhicheverPathAddsItToTheBook() {
 // : , Cache
 // . AlamatPath, 
 // Pengguna, 
        //
 // : saveOrUpdate DTO Alamat, 
        DeviceAddressBookDao addressBookDao = mock(DeviceAddressBookDao.class);
        RedisUtils redisUtils = mock(RedisUtils.class);
        DeviceService deviceService = mock(DeviceService.class);
        when(addressBookDao.selectOne(any())).thenReturn(null);
        when(addressBookDao.selectList(null)).thenReturn(List.of());
        when(deviceService.getOwnedDeviceByMacAddress(anyString())).thenReturn(null);
        DeviceAddressBookServiceImpl service = new DeviceAddressBookServiceImpl(
                addressBookDao, redisUtils, deviceService, mock(SysParamsService.class));

        service.saveOrUpdate(MAC, "ff:ee:dd:cc:bb:AB", null, true);

        ArgumentCaptor<DeviceAddressBookEntity> entityCaptor = ArgumentCaptor.forClass(DeviceAddressBookEntity.class);
        verify(addressBookDao).insertAddressBook(entityCaptor.capture());
 assertEquals("abPerangkat", entityCaptor.getValue().getAlias(),
 "MAC , , ");
    }

    /**
 * 
     *
     * <p>
 * Konsol Web MrGreat Vue targetMac alias allDevices , , 
 * console . : , 
 * , 
     */
    @Test
    void listPutsTheMostRecentlyTouchedEntryFirst() {
        DeviceAddressBookDao addressBookDao = mock(DeviceAddressBookDao.class);
        RedisUtils redisUtils = mock(RedisUtils.class);
 DeviceAddressBookEntity older = row(MAC, OTHER_MAC, "");
        older.setUpdateDate(new Date(1767321840000L));
 DeviceAddressBookEntity newer = row(MAC, THIRD_MAC, "");
        newer.setUpdateDate(new Date(1778000000000L));
 DeviceAddressBookEntity neverTouched = row(MAC, "00:11:22:33:44:88", "");
        when(addressBookDao.getAddressBookList(MAC)).thenReturn(
                new ArrayList<>(List.of(older, neverTouched, newer)));
        DeviceAddressBookServiceImpl service = new DeviceAddressBookServiceImpl(
                addressBookDao, redisUtils, mock(DeviceService.class), mock(SysParamsService.class));

        List<DeviceAddressBookEntity> rows = service.getAddressBookList(MAC);

 assertEquals(List.of("", "", ""), rows.stream().map(DeviceAddressBookEntity::getAlias).toList(),
 ", ");
    }


    private Map<String, String> namesByTargetMac(List<DeviceAddressBookEntity> rows) {
        Map<String, String> byAlias = new HashMap<>();
        for (DeviceAddressBookEntity row : rows) {
            byAlias.put(row.getAlias(), row.getTargetMac());
        }
        return byAlias;
    }

    @Test
    void callByNicknameFallsBackToMacSuffixWhenCallerHasNoAlias() {
        DeviceAddressBookDao addressBookDao = mock(DeviceAddressBookDao.class);
        RedisUtils redisUtils = mock(RedisUtils.class);
        DeviceService deviceService = mock(DeviceService.class);
        SysParamsService sysParamsService = mock(SysParamsService.class);
        DeviceAddressBookServiceImpl service = new DeviceAddressBookServiceImpl(
                addressBookDao, redisUtils, deviceService, sysParamsService);

        Map<String, Map<String, String>> books = new HashMap<>();
        Map<String, String> callerBook = new HashMap<>();
        callerBook.put("office", OTHER_MAC + "|1");
        books.put(MAC, callerBook);
        when(redisUtils.get(RedisKeys.getAddressBookKey())).thenReturn(books);
        when(deviceService.getDeviceByMacAddress(MAC)).thenReturn(null);
        when(sysParamsService.getValue("server.mqtt_manager_api", true)).thenReturn("127.0.0.1:1883");
        when(sysParamsService.getValue(Constant.SERVER_MQTT_SECRET, true)).thenReturn("gateway-key");

 // http , , 127.0.0.1:1883 Permintaan
        AtomicReference<String> sentUrl = new AtomicReference<>();
        AtomicReference<String> sentBody = new AtomicReference<>();
        Map<String, Object> result;
        try (MockedStatic<MqttGatewayAuthorization> gateway = mockStatic(MqttGatewayAuthorization.class)) {
            gateway.when(() -> MqttGatewayAuthorization.postJson(
                            anyString(), anyString(), anyString(), any(), anyInt()))
                    .thenAnswer(invocation -> {
                        sentUrl.set(invocation.getArgument(0));
                        sentBody.set(invocation.getArgument(1));
                        return "{\"status\":\"success\",\"message\":\"ok\"}";
                    });
            result = service.callByNickname(MAC, "office", false);
        }

        assertEquals("success", result.get("status"));
        assertEquals("http://127.0.0.1:1883/api/call/request", sentUrl.get());
 assertTrue(sentBody.get().contains("55Perangkat"),
 ": " + sentBody.get());
    }
}
