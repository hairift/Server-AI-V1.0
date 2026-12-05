package mrgreat.modules.agent.controller;

import static org.junit.jupiter.api.Assertions.assertEquals;
import static org.junit.jupiter.api.Assertions.assertTrue;

import java.time.Instant;
import java.time.LocalDateTime;
import java.time.ZoneId;

import org.junit.jupiter.api.DisplayName;
import org.junit.jupiter.api.Test;

import com.fasterxml.jackson.databind.JsonNode;
import com.fasterxml.jackson.databind.ObjectMapper;

import mrgreat.modules.agent.dto.AgentChatSessionDTO;
import mrgreat.modules.security.config.WebMvcConfig;

@DisplayName("Waktu JSON ")
class AgentChatTimeOutputTest {

 /** 2026-07-10T13:21:42Z, Waktu 21:21:42 */
    private static final Instant INSTANT = Instant.parse("2026-07-10T13:21:42Z");
    private static final long EPOCH_MILLIS = INSTANT.toEpochMilli();
    private static final ZoneId DISPLAY_ZONE = ZoneId.of("Asia/Shanghai");

    @Test
 @DisplayName(" DTO: Waktu, Teks")
    void sessionPayloadKeepsBothFields() {
        AgentChatSessionDTO session = new AgentChatSessionDTO();
        session.setCreatedAtTimestamp(EPOCH_MILLIS);
        session.setCreatedAt(LocalDateTime.ofInstant(INSTANT, DISPLAY_ZONE));

        JsonNode payload = objectMapper().valueToTree(session);

 assertTrue(payload.path("createdAtTimestamp").isTextual(), "Long Waktu");
        assertEquals(EPOCH_MILLIS, Long.parseLong(payload.path("createdAtTimestamp").asText()));
        assertEquals("2026-07-10 21:21:42", payload.path("createdAt").asText(),
 ", KlienWaktu");
    }

    @Test
 @DisplayName(" DTO: Waktu, 1970")
    void sessionPayloadKeepsNulls() {
        JsonNode payload = objectMapper().valueToTree(new AgentChatSessionDTO());

        assertTrue(payload.path("createdAtTimestamp").isNull());
        assertTrue(payload.path("createdAt").isNull());
    }

    private ObjectMapper objectMapper() {
        return new WebMvcConfig().jackson2HttpMessageConverter().getObjectMapper();
    }
}
