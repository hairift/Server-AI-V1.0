package mrgreat.modules.agent.controller;

import java.io.IOException;
import java.io.OutputStream;
import java.net.URLEncoder;
import java.nio.charset.StandardCharsets;
import java.util.ArrayList;
import java.util.Date;
import java.util.List;
import java.util.Map;
import java.util.UUID;

import org.apache.commons.lang3.StringUtils;
import org.apache.shiro.authz.annotation.RequiresPermissions;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RestController;

import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.tags.Tag;
import jakarta.servlet.http.HttpServletResponse;
import jakarta.validation.Valid;
import lombok.RequiredArgsConstructor;
import mrgreat.common.constant.Constant;
import mrgreat.common.exception.ErrorCode;
import mrgreat.common.exception.RenException;
import mrgreat.common.page.PageData;
import mrgreat.common.redis.RedisKeys;
import mrgreat.common.redis.RedisUtils;
import mrgreat.common.user.UserDetail;
import mrgreat.common.utils.DateUtils;
import mrgreat.common.utils.MessageUtils;
import mrgreat.common.utils.Result;
import mrgreat.modules.agent.dto.AgentChatHistoryDTO;
import mrgreat.modules.agent.dto.AgentChatHistoryReportDTO;
import mrgreat.modules.agent.dto.AgentChatSessionDTO;
import mrgreat.modules.agent.service.AgentChatHistoryService;
import mrgreat.modules.agent.service.AgentService;
import mrgreat.modules.agent.service.biz.AgentChatHistoryBizService;
import mrgreat.modules.security.user.SecurityUser;

@Tag(name = "Agen AI")
@RequiredArgsConstructor
@RestController
@RequestMapping("/agent/chat-history")
public class AgentChatHistoryController {
    private final AgentChatHistoryBizService agentChatHistoryBizService;
    private final AgentChatHistoryService agentChatHistoryService;
    private final AgentService agentService;
    private final RedisUtils redisUtils;

    /**
 * Layanan MrGreatPermintaan
     * <p>
 * Layanan MrGreatPermintaan, Base64AudioData. 
     *
 * @param request UnggahBerkasPermintaan
     */
 @Operation(summary = "Layanan MrGreatPermintaan")
    @PostMapping("/report")
    public Result<Boolean> uploadFile(@Valid @RequestBody AgentChatHistoryReportDTO request) {
        Boolean result = agentChatHistoryBizService.report(request);
        return new Result<Boolean>().ok(result);
    }

    /**
 * AmbilUnduh
     * 
 * @param agentId Agen AIID
 * @param sessionId ID
 * @return UUIDUnduh
     */
 @Operation(summary = "AmbilUnduh")
    @RequiresPermissions("sys:role:normal")
    @PostMapping("/getDownloadUrl/{agentId}/{sessionId}")
    public Result<String> getDownloadUrl(@PathVariable("agentId") String agentId,
            @PathVariable("sessionId") String sessionId) {
 // AmbilPengguna
        UserDetail user = SecurityUser.getUser();
 // Izin
        if (!agentService.checkAgentPermission(agentId, user.getId())) {
            throw new RenException(ErrorCode.CHAT_HISTORY_NO_PERMISSION);
        }

 // UUID
        String uuid = UUID.randomUUID().toString();
 // agentIdsessionIdRedis, FormatagentId:sessionId
        redisUtils.set(RedisKeys.getChatHistoryKey(uuid), agentId + ":" + sessionId);

        return new Result<String>().ok(uuid);
    }

    /**
 * Unduh
     * 
 * @param uuid Unduh
 * @param response HTTPRespons
     */
 @Operation(summary = "Unduh")
    @GetMapping("/download/{uuid}/current")
    public void downloadCurrentSession(@PathVariable("uuid") String uuid,
            HttpServletResponse response) {
 // RedisAmbilagentIdsessionId
        String agentSessionInfo = (String) redisUtils.get(RedisKeys.getChatHistoryKey(uuid));
        if (StringUtils.isBlank(agentSessionInfo)) {
            throw new RenException(ErrorCode.DOWNLOAD_LINK_EXPIRED);
        }

        try {
 // UraiagentIdsessionId
            String[] parts = agentSessionInfo.split(":");
            if (parts.length != 2) {
                throw new RenException(ErrorCode.DOWNLOAD_LINK_INVALID);
            }
            String agentId = parts[0];
            String sessionId = parts[1];

 // Unduh
            downloadChatHistory(agentId, List.of(sessionId), response);
        } finally {
 // UnduhHapusUUID, 
            redisUtils.delete(RedisKeys.getChatHistoryKey(uuid));
        }
    }

    /**
 * Unduh20
     * 
 * @param uuid Unduh
 * @param response HTTPRespons
     */
 @Operation(summary = "Unduh20")
    @GetMapping("/download/{uuid}/previous")
    public void downloadCurrentSessionWithPrevious(@PathVariable("uuid") String uuid,
            HttpServletResponse response) {
 // RedisAmbilagentIdsessionId
        String agentSessionInfo = (String) redisUtils.get(RedisKeys.getChatHistoryKey(uuid));
        if (StringUtils.isBlank(agentSessionInfo)) {
            throw new RenException(ErrorCode.DOWNLOAD_LINK_EXPIRED);
        }

        try {
 // UraiagentIdsessionId
            String[] parts = agentSessionInfo.split(":");
            if (parts.length != 2) {
                throw new RenException(ErrorCode.DOWNLOAD_LINK_INVALID);
            }
            String agentId = parts[0];
            String sessionId = parts[1];

 // AmbilDaftar
            Map<String, Object> params = Map.of(
                    "agentId", agentId,
                    Constant.PAGE, 1,
 Constant.LIMIT, 1000 // Ambil
            );
            PageData<AgentChatSessionDTO> sessionPage = agentChatHistoryService.getSessionListByAgentId(params);
            List<AgentChatSessionDTO> allSessions = sessionPage.getList();

 // Daftar
            int currentIndex = -1;
            for (int i = 0; i < allSessions.size(); i++) {
                if (allSessions.get(i).getSessionId().equals(sessionId)) {
                    currentIndex = i;
                    break;
                }
            }

 // , 20ID
            List<String> sessionIdsToDownload = new ArrayList<>();
            if (currentIndex != -1) {
 // , ()20()
 int endIndex = Math.min(allSessions.size() - 1, currentIndex + 20); // 
                for (int i = currentIndex; i <= endIndex; i++) {
                    sessionIdsToDownload.add(allSessions.get(i).getSessionId());
                }
            }

 // , Unduh
            if (sessionIdsToDownload.isEmpty()) {
                sessionIdsToDownload.add(sessionId);
            }
            downloadChatHistory(agentId, sessionIdsToDownload, response);
        } finally {
 // UnduhHapusUUID, 
            redisUtils.delete(RedisKeys.getChatHistoryKey(uuid));
        }
    }

    /**
 * Unduh
     * 
 * @param agentId Agen AIID
 * @param sessionIds IDDaftar
 * @param response HTTPRespons
     */
    private void downloadChatHistory(String agentId, List<String> sessionIds, HttpServletResponse response) {
        try {
 // Respons
            response.setContentType("text/plain;charset=UTF-8");
            String fileName = URLEncoder.encode("history.txt", StandardCharsets.UTF_8.toString());
            response.setHeader("Content-Disposition", "attachment;filename=" + fileName);

 // AmbilRespons
            try (OutputStream out = response.getOutputStream()) {
 // 
                for (String sessionId : sessionIds) {
 // Ambil
                    List<AgentChatHistoryDTO> chatHistoryList = agentChatHistoryService
                            .getChatHistoryBySessionId(agentId, sessionId);

 // AmbilPesanBuatWaktuWaktu
                    if (!chatHistoryList.isEmpty()) {
                        Date firstMessageTime = chatHistoryList.get(0).getCreatedAt();
                        String sessionTimeStr = DateUtils.format(firstMessageTime, DateUtils.DATE_TIME_PATTERN);
                        out.write((sessionTimeStr + "\n").getBytes(StandardCharsets.UTF_8));
                    }

                    for (AgentChatHistoryDTO message : chatHistoryList) {
                        String role = message.getChatType() == 1 ? MessageUtils.getMessage(ErrorCode.CHAT_ROLE_USER)
                                : MessageUtils.getMessage(ErrorCode.CHAT_ROLE_AGENT);
                        String direction = message.getChatType() == 1 ? ">>" : "<<";
                        Date messageTime = message.getCreatedAt();
                        String messageTimeStr = DateUtils.format(messageTime, DateUtils.DATE_TIME_PATTERN);
                        String content = message.getContent();

                        String line = "[" + role + "]-[" + messageTimeStr + "]" + direction + ":" + content + "\n";
                        out.write(line.getBytes(StandardCharsets.UTF_8));
                    }

 // 
                    if (sessionIds.indexOf(sessionId) < sessionIds.size() - 1) {
                        out.write("\n".getBytes(StandardCharsets.UTF_8));
                    }
                }

                out.flush();
            }
        } catch (IOException e) {
            e.printStackTrace();
        }
    }
}
