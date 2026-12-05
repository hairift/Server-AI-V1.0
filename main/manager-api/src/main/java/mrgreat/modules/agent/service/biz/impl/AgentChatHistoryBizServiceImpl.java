package mrgreat.modules.agent.service.biz.impl;

import java.util.Base64;
import java.util.Date;
import java.util.Objects;

import org.springframework.stereotype.Service;
import org.springframework.transaction.annotation.Transactional;

import lombok.RequiredArgsConstructor;
import lombok.extern.slf4j.Slf4j;
import mrgreat.common.constant.Constant;
import mrgreat.common.redis.RedisKeys;
import mrgreat.common.redis.RedisUtils;
import mrgreat.modules.agent.dto.AgentChatHistoryReportDTO;
import mrgreat.modules.agent.entity.AgentChatHistoryEntity;
import mrgreat.modules.agent.entity.AgentEntity;
import mrgreat.modules.agent.service.AgentChatAudioService;
import mrgreat.modules.agent.service.AgentChatHistoryService;
import mrgreat.modules.agent.service.AgentChatSummaryService;
import mrgreat.modules.agent.service.AgentService;
import mrgreat.modules.agent.service.biz.AgentChatHistoryBizService;
import mrgreat.modules.device.entity.DeviceEntity;
import mrgreat.modules.device.service.DeviceService;

/**
 * {@link AgentChatHistoryBizService} impl
 *
 * @author Goody
 * @version 1.0, 2025/4/30
 * @since 1.0.0
 */
@Service
@Slf4j
@RequiredArgsConstructor
public class AgentChatHistoryBizServiceImpl implements AgentChatHistoryBizService {
    private final AgentService agentService;
    private final AgentChatHistoryService agentChatHistoryService;
    private final AgentChatAudioService agentChatAudioService;
    private final AgentChatSummaryService agentChatSummaryService;
    private final RedisUtils redisUtils;
    private final DeviceService deviceService;

    /**
 * Proses, BerkasUnggah
     *
 * @param report 
 * @return UnggahHasil, trueBerhasil, falseGagal
     */
    @Override
    @Transactional(rollbackFor = Exception.class)
    public Boolean report(AgentChatHistoryReportDTO report) {
        String macAddress = report.getMacAddress();
        Byte chatType = report.getChatType();
        Long reportTimeMillis = null != report.getReportTime() ? report.getReportTime()
                : System.currentTimeMillis();
 log.info("MrGreatPerangkatPermintaan: macAddress={}, type={} reportTime={}", macAddress, chatType, reportTimeMillis);

 // PerangkatMACAlamatCariDefaultAgen AI, 
        AgentEntity agentEntity = agentService.getDefaultAgentByMacAddress(macAddress);
        if (agentEntity == null) {
            return Boolean.FALSE;
        }

        Integer chatHistoryConf = agentEntity.getChatHistoryConf();
        String agentId = agentEntity.getId();

        if (Objects.equals(chatHistoryConf, Constant.ChatHistoryConfEnum.RECORD_TEXT.getCode())) {
            saveChatText(report, agentId, macAddress, null, reportTimeMillis);
        } else if (Objects.equals(chatHistoryConf, Constant.ChatHistoryConfEnum.RECORD_TEXT_AUDIO.getCode())) {
            String audioId = saveChatAudio(report);
            saveChatText(report, agentId, macAddress, audioId, reportTimeMillis);
        }

 // PerbaruiPerangkatWaktu
        redisUtils.set(RedisKeys.getAgentDeviceLastConnectedAtById(agentId), new Date());

 // PerbaruiPerangkatKoneksiWaktu
        DeviceEntity device = deviceService.getDeviceByMacAddress(macAddress);
        if (device != null) {
            deviceService.updateDeviceConnectionInfo(agentId, device.getId(), null);
        } else {
 log.warn(", macAlamat {} Perangkat", macAddress);
        }

        return Boolean.TRUE;
    }

    /**
 * base64report.getOpusDataBase64(),ai_agent_chat_audio
     */
    private String saveChatAudio(AgentChatHistoryReportDTO report) {
        String audioId = null;

        if (report.getAudioBase64() != null && !report.getAudioBase64().isEmpty()) {
            try {
                byte[] audioData = Base64.getDecoder().decode(report.getAudioBase64());
                audioId = agentChatAudioService.saveAudio(audioData);
 log.info("AudioDataSimpanBerhasil, audioId={}", audioId);
            } catch (Exception e) {
 log.error("AudioDataSimpanGagal", e);
                return null;
            }
        }
        return audioId;
    }

    /**
 * Data
     */
    private void saveChatText(AgentChatHistoryReportDTO report, String agentId, String macAddress, String audioId,
            Long reportTime) {
 // 
        AgentChatHistoryEntity entity = AgentChatHistoryEntity.builder()
                .macAddress(macAddress)
                .agentId(agentId)
                .sessionId(report.getSessionId())
                .chatType(report.getChatType())
                .content(report.getContent())
                .audioId(audioId)
                .createdAt(new Date(reportTime))
 // NOTE(haotian): 2025/5/26 updateAt, createAt, 
                .build();

 // SimpanData
        agentChatHistoryService.save(entity);

 log.info("Perangkat {} Agen AI {} Berhasil", macAddress, agentId);
    }
}
