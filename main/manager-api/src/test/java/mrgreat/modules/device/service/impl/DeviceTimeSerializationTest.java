package mrgreat.modules.device.service.impl;

import static org.junit.jupiter.api.Assertions.assertAll;
import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.time.Instant;
import java.time.ZoneId;
import java.util.Date;
import java.util.List;

import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.ValueSource;

import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;

import mrgreat.modules.device.entity.DeviceEntity;
import mrgreat.modules.device.vo.UserShowDeviceListVO;
import mrgreat.modules.security.config.WebMvcConfig;

@DisplayName("PerangkatWaktu")
class DeviceTimeSerializationTest {

 @ParameterizedTest(name = " {0}")
    @ValueSource(strings = { "Asia/Shanghai", "America/Sao_Paulo" })
 @DisplayName("#3280 WaktuKoneksiWaktu")
    void serializedDeviceTimesDescribeTheSameInstantAcrossBrowserTimeZones(String browserTimeZone) {
        Instant connectedAt = Instant.parse("2026-07-10T13:21:42Z");
        DeviceEntity entity = new DeviceEntity();
        entity.setCreateDate(Date.from(connectedAt));
        entity.setLastConnectedAt(Date.from(connectedAt));

        DeviceServiceImpl deviceService = serviceReturning(entity);
        UserShowDeviceListVO device = deviceService.getUserDeviceList(1L, "agent-id").getFirst();

        ObjectMapper objectMapper = new WebMvcConfig().jackson2HttpMessageConverter().getObjectMapper();
        JsonNode payload = objectMapper.valueToTree(device);
        Instant createDate = Instant.ofEpochMilli(
                Long.parseLong(payload.path("createDateTimestamp").asText()));
        Instant lastConnectedAt = Instant.ofEpochMilli(
                Long.parseLong(payload.path("lastConnectedAtTimestamp").asText()));
        ZoneId browserZone = ZoneId.of(browserTimeZone);

        assertAll(
                () -> assertTrue(payload.path("createDateTimestamp").isTextual(),
 "Long Waktu JSON "),
                () -> assertTrue(payload.path("lastConnectedAtTimestamp").isTextual(),
 "Long Waktu JSON "),
                () -> assertEquals(connectedAt, createDate,
 "createDateTimestamp Waktu"),
                () -> assertEquals(connectedAt, lastConnectedAt,
 "lastConnectedAtTimestamp Waktu"),
                () -> assertEquals(lastConnectedAt.atZone(browserZone).toLocalDateTime(),
                        createDate.atZone(browserZone).toLocalDateTime(),
 "WaktuKoneksiWaktuWaktu"),
                () -> assertTrue(payload.path("createDate").isTextual(),
 " createDate "));
    }

    @Test
 @DisplayName("Waktu null")
    void nullDeviceTimesRemainNull() {
        DeviceEntity entity = new DeviceEntity();
        DeviceServiceImpl deviceService = serviceReturning(entity);

        UserShowDeviceListVO device = deviceService.getUserDeviceList(1L, "agent-id").getFirst();
        ObjectMapper objectMapper = new WebMvcConfig().jackson2HttpMessageConverter().getObjectMapper();
        JsonNode payload = objectMapper.valueToTree(device);

        assertAll(
                () -> assertTrue(payload.path("createDateTimestamp").isNull()),
                () -> assertTrue(payload.path("lastConnectedAtTimestamp").isNull()),
                () -> assertTrue(payload.path("createDate").isNull()));
    }

 @ParameterizedTest(name = "Status {0}")
    @ValueSource(ints = { 0, 1 })
 @DisplayName("#3299 PerangkatDaftar autoUpdate Status")
    void serializedDeviceContainsAutoUpdateState(int autoUpdate) {
        DeviceEntity entity = new DeviceEntity();
        entity.setAutoUpdate(autoUpdate);
        DeviceServiceImpl deviceService = serviceReturning(entity);

        UserShowDeviceListVO device = deviceService.getUserDeviceList(1L, "agent-id").getFirst();
        ObjectMapper objectMapper = new WebMvcConfig().jackson2HttpMessageConverter().getObjectMapper();
        JsonNode payload = objectMapper.valueToTree(device);

        assertAll(
                () -> assertEquals(autoUpdate, device.getAutoUpdate()),
                () -> assertEquals(autoUpdate, payload.path("autoUpdate").asInt()),
                () -> assertTrue(payload.path("otaUpgrade").isMissingNode(),
 "PerangkatDaftar otaUpgrade"));
    }

    private DeviceServiceImpl serviceReturning(DeviceEntity entity) {
        return new DeviceServiceImpl(null, null, null, null, null, null) {
            @Override
            public List<DeviceEntity> getUserDevices(Long userId, String agentId) {
                return List.of(entity);
            }
        };
    }
}
