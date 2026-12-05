package mrgreat.modules.agent.service.impl;

import static org.junit.jupiter.api.Assertions.assertEquals;

import java.sql.Timestamp;
import java.time.LocalDateTime;
import java.util.List;
import java.util.Map;
import java.util.UUID;

import org.junit.jupiter.api.BeforeAll;
import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;
import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.boot.test.context.SpringBootTest;
import org.springframework.jdbc.core.JdbcTemplate;
import org.springframework.test.context.ActiveProfiles;
import org.springframework.test.context.DynamicPropertyRegistry;
import org.springframework.test.context.DynamicPropertySource;
import org.springframework.transaction.annotation.Transactional;

import mrgreat.common.constant.Constant;
import mrgreat.common.page.PageData;
import mrgreat.modules.agent.dto.AgentChatHistoryDTO;
import mrgreat.modules.agent.dto.AgentChatSessionDTO;
import mrgreat.modules.agent.service.AgentChatHistoryService;
import mrgreat.testsupport.IntegrationTestEnvironment;

/**
 * Waktu: MySQL, Koneksi Asia/Shanghai; 
 * {@code LocalDateTime.atZone(ZoneOffset.UTC)} , 8 . 
 */
@SpringBootTest
@ActiveProfiles("dev")
@Transactional
@DisplayName("Waktu")
class AgentChatTimestampIntegrationTest {

 /** 2026-07-10T13:21:42.123Z, Waktu 21:21:42.123 */
    private static final long WRITTEN_INSTANT = 1783689702123L;

 /** +08 Koneksi */
    private static final LocalDateTime WALL_CLOCK_IN_SHANGHAI = LocalDateTime.of(2026, 7, 10, 21, 21, 42, 123_000_000);

    @BeforeAll
    static void checkDependencies() {
        IntegrationTestEnvironment.requireDatabaseAndRedis();
    }

    /**
 * File Konfigurasi, DataKoneksi +08. 
 * dev Konfigurasi UTC, (+08). 
     */
    @DynamicPropertySource
    static void connectWithNonUtcTimezone(DynamicPropertyRegistry registry) {
        String url = IntegrationTestEnvironment.resolveDatasourceUrl();
        if (url == null || url.isBlank()) {
            return;
        }
        String shanghai = withServerTimezone(url, "Asia/Shanghai");
        registry.add("spring.datasource.druid.url", () -> shanghai);
        registry.add("spring.datasource.url", () -> shanghai);
    }

    @Autowired
    private AgentChatHistoryService agentChatHistoryService;

    @Autowired
    private JdbcTemplate jdbc;

    @Test
 @DisplayName("Waktu, ")
    void sessionTimestampPointsToWrittenInstant() {
        String agentId = uniqueId("agent");
        String sessionId = uniqueId("session");
        insertMessage(agentId, sessionId, WRITTEN_INSTANT);

        PageData<AgentChatSessionDTO> page = agentChatHistoryService.getSessionListByAgentId(
                Map.of("agentId", agentId, Constant.PAGE, 1, Constant.LIMIT, 10));

 assertEquals(1, page.getList().size(), "");
        AgentChatSessionDTO session = page.getList().get(0);
        assertEquals(WRITTEN_INSTANT, session.getCreatedAtTimestamp(),
 "Waktu; 8 LocalDateTime ");
        assertEquals(WALL_CLOCK_IN_SHANGHAI, session.getCreatedAt(),
 ": +08 KoneksiWaktu");
    }

    @Test
 @DisplayName("PesanWaktu, Waktu")
    void messageTimestampPointsToWrittenInstant() {
        String agentId = uniqueId("agent");
        String sessionId = uniqueId("session");
        insertMessage(agentId, sessionId, WRITTEN_INSTANT);

        List<AgentChatHistoryDTO> messages = agentChatHistoryService.getChatHistoryBySessionId(agentId, sessionId);

 assertEquals(1, messages.size(), "Pesan");
        assertEquals(WRITTEN_INSTANT, messages.get(0).getCreatedAtTimestamp());
        assertEquals(WRITTEN_INSTANT, messages.get(0).getCreatedAt().getTime(),
 ": ");
    }

 /** setTimestamp , Koneksi */
    private void insertMessage(String agentId, String sessionId, long instant) {
        Timestamp timestamp = new Timestamp(instant);
        jdbc.update("INSERT INTO ai_agent_chat_history"
                + " (mac_address, agent_id, session_id, chat_type, content, created_at, updated_at)"
                + " VALUES (?, ?, ?, ?, ?, ?, ?)",
 "aa:bb:cc:dd:ee:ff", agentId, sessionId, 1, "", timestamp, timestamp);
    }

    private static String uniqueId(String prefix) {
        return prefix + "-" + UUID.randomUUID().toString().replace("-", "").substring(0, 12);
    }

 /** Koneksi serverTimezone , Parameter */
    static String withServerTimezone(String url, String zone) {
        if (url.contains("serverTimezone=")) {
            return url.replaceAll("serverTimezone=[^&]*", "serverTimezone=" + zone);
        }
        String separator = url.contains("?") ? "&" : "?";
        return url + separator + "serverTimezone=" + zone;
    }
}
