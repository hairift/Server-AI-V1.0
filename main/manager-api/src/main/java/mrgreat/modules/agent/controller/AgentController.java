package mrgreat.modules.agent.controller;

import java.util.List;
import java.util.Map;
import java.util.UUID;

import org.apache.commons.lang3.StringUtils;
import org.apache.shiro.authz.annotation.RequiresPermissions;
import org.springframework.http.HttpHeaders;
import org.springframework.http.MediaType;
import org.springframework.http.ResponseEntity;
import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.PutMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.Parameter;
import io.swagger.v3.oas.annotations.Parameters;
import io.swagger.v3.oas.annotations.tags.Tag;
import jakarta.validation.Valid;
import lombok.AllArgsConstructor;
import mrgreat.common.constant.Constant;
import mrgreat.common.exception.ErrorCode;
import mrgreat.common.exception.RenException;
import mrgreat.common.page.PageData;
import mrgreat.common.redis.RedisKeys;
import mrgreat.common.redis.RedisUtils;
import mrgreat.common.user.UserDetail;
import mrgreat.common.utils.JsonUtils;
import mrgreat.common.utils.Result;
import mrgreat.common.utils.ResultUtils;
import mrgreat.modules.agent.dto.AgentChatHistoryDTO;
import mrgreat.modules.agent.dto.AgentChatSessionDTO;
import mrgreat.modules.agent.dto.AgentCreateDTO;
import mrgreat.modules.agent.dto.AgentDTO;
import mrgreat.modules.agent.dto.AgentMemoryDTO;
import mrgreat.modules.agent.dto.AgentUpdateDTO;
import mrgreat.modules.agent.entity.AgentEntity;
import mrgreat.modules.agent.dto.AgentTagDTO;
import mrgreat.modules.agent.entity.AgentTagEntity;
import mrgreat.modules.agent.service.AgentTagService;
import mrgreat.modules.agent.service.AgentChatAudioService;
import mrgreat.modules.agent.service.AgentChatHistoryService;
import mrgreat.modules.agent.service.AgentChatSummaryService;
import mrgreat.modules.agent.service.AgentService;
import mrgreat.modules.agent.vo.AgentChatHistoryUserVO;
import mrgreat.modules.agent.vo.AgentInfoVO;
import mrgreat.modules.security.user.SecurityUser;

@Tag(name = "Agen AI")
@AllArgsConstructor
@RestController
@RequestMapping("/agent")
public class AgentController {
    private static final long AUDIO_PLAY_TOKEN_EXPIRE_SECONDS = 300L;

    private final AgentService agentService;
    private final AgentChatHistoryService agentChatHistoryService;
    private final AgentChatAudioService agentChatAudioService;
    private final AgentChatSummaryService agentChatSummaryService;
    private final RedisUtils redisUtils;
    private final AgentTagService agentTagService;

    private void requireAgentPermission(String agentId) {
        if (!agentService.checkAgentPermission(agentId, SecurityUser.getUserId())) {
            throw new RenException(ErrorCode.NO_PERMISSION);
        }
    }

    private String requireSessionAgent(String sessionId) {
        String agentId = agentChatHistoryService.getAgentIdBySessionId(sessionId);
        if (StringUtils.isBlank(agentId)) {
            throw new RenException(ErrorCode.AGENT_NOT_FOUND);
        }
        agentService.getAgentById(agentId);
        return agentId;
    }

    private String requireAudioPermission(String audioId) {
        String agentId = agentChatHistoryService.getAgentIdByAudioId(audioId);
        if (StringUtils.isBlank(agentId)) {
            throw new RenException(ErrorCode.NO_PERMISSION);
        }
        requireAgentPermission(agentId);
        return agentId;
    }

    @GetMapping("/list")
 @Operation(summary = "AmbilPenggunaAgen AIDaftar")
    @RequiresPermissions("sys:role:normal")
    public Result<List<AgentDTO>> getUserAgents(
            @RequestParam(value = "keyword", required = false) String keyword,
            @RequestParam(value = "searchType", defaultValue = "name") String searchType) {
        UserDetail user = SecurityUser.getUser();

 // getUserAgents, Cari
        List<AgentDTO> agents = agentService.getUserAgents(user.getId(), keyword, searchType);
        return new Result<List<AgentDTO>>().ok(agents);
    }

    @GetMapping("/all")
 @Operation(summary = "Agen AIDaftar()")
    @RequiresPermissions("sys:role:superAdmin")
    @Parameters({
 @Parameter(name = Constant.PAGE, description = ", 1", required = true),
 @Parameter(name = Constant.LIMIT, description = "", required = true),
    })
    public Result<PageData<AgentEntity>> adminAgentList(
            @Parameter(hidden = true) @RequestParam Map<String, Object> params) {
        PageData<AgentEntity> page = agentService.adminAgentList(params);
        return new Result<PageData<AgentEntity>>().ok(page);
    }

    @GetMapping("/{id}")
 @Operation(summary = "AmbilAgen AIDetail")
    @RequiresPermissions("sys:role:normal")
    public Result<AgentInfoVO> getAgentById(@PathVariable("id") String id) {
        AgentInfoVO agent = agentService.getAgentById(id, SecurityUser.getUserId());
        return ResultUtils.success(agent);
    }

    @PostMapping
 @Operation(summary = "BuatAgen AI")
    @RequiresPermissions("sys:role:normal")
    public Result<String> save(@RequestBody @Valid AgentCreateDTO dto) {
        String agentId = agentService.createAgent(dto);
        return new Result<String>().ok(agentId);
    }

    @PutMapping("/saveMemory/{macAddress}")
 @Operation(summary = "PerangkatidPerbaruiAgen AI")
    @RequiresPermissions("sys:role:normal")
    public Result<Void> updateByDeviceId(@PathVariable String macAddress, @RequestBody @Valid AgentMemoryDTO dto) {
        agentService.updateAgentMemoryByDeviceMacAddress(macAddress, dto, SecurityUser.getUserId());
        return new Result<Void>().ok(null);
    }

    @PostMapping("/chat-summary/{sessionId}/save")
 @Operation(summary = "IDSimpan()")
    public Result<Void> generateAndSaveChatSummary(@PathVariable String sessionId) {
        requireSessionAgent(sessionId);
        try {
 // Tugas, BerhasilRespons
            new Thread(() -> {
                try {
                    agentChatSummaryService.generateAndSaveChatSummary(sessionId);
 System.out.println(" " + sessionId + " ");
                } catch (Exception e) {
 System.err.println(" " + sessionId + " Gagal: " + e.getMessage());
                }
            }).start();

 // BerhasilRespons, 
            return new Result<Void>().ok(null);
        } catch (Exception e) {
 return new Result<Void>().error("MulaiTugasGagal: " + e.getMessage());
        }
    }

    @PostMapping("/chat-title/{sessionId}/generate")
 @Operation(summary = "ID")
    public Result<Void> generateAndSaveChatTitle(@PathVariable String sessionId) {
        requireSessionAgent(sessionId);
        agentChatSummaryService.generateAndSaveChatTitle(sessionId);
        return new Result<Void>().ok(null);
    }

    @PutMapping("/{id}")
 @Operation(summary = "PerbaruiAgen AI")
    @RequiresPermissions("sys:role:normal")
    public Result<Void> update(@PathVariable String id, @RequestBody @Valid AgentUpdateDTO dto) {
        agentService.updateAgentById(id, dto, SecurityUser.getUserId());
        return new Result<>();
    }

    @DeleteMapping("/{id}")
 @Operation(summary = "HapusAgen AI")
    @RequiresPermissions("sys:role:normal")
    public Result<Void> delete(@PathVariable String id) {
        agentService.deleteAgentById(id, SecurityUser.getUserId());
        return new Result<>();
    }

    @GetMapping("/{id}/sessions")
 @Operation(summary = "AmbilAgen AIDaftar")
    @RequiresPermissions("sys:role:normal")
    @Parameters({
 @Parameter(name = Constant.PAGE, description = ", 1", required = true),
 @Parameter(name = Constant.LIMIT, description = "", required = true),
    })
    public Result<PageData<AgentChatSessionDTO>> getAgentSessions(
            @PathVariable("id") String id,
            @Parameter(hidden = true) @RequestParam Map<String, Object> params) {
        requireAgentPermission(id);
        params.put("agentId", id);
        PageData<AgentChatSessionDTO> page = agentChatHistoryService.getSessionListByAgentId(params);
        return new Result<PageData<AgentChatSessionDTO>>().ok(page);
    }

    @GetMapping("/{id}/chat-history/{sessionId}")
 @Operation(summary = "AmbilAgen AI")
    @RequiresPermissions("sys:role:normal")
    public Result<List<AgentChatHistoryDTO>> getAgentChatHistory(
            @PathVariable("id") String id,
            @PathVariable("sessionId") String sessionId) {
 // AmbilPengguna
        UserDetail user = SecurityUser.getUser();

 // Izin
        if (!agentService.checkAgentPermission(id, user.getId())) {
 return new Result<List<AgentChatHistoryDTO>>().error("IzinAgen AI");
        }

 // Cari
        List<AgentChatHistoryDTO> result = agentChatHistoryService.getChatHistoryBySessionId(id, sessionId);
        return new Result<List<AgentChatHistoryDTO>>().ok(result);
    }

    @GetMapping("/{id}/chat-history/user")
 @Operation(summary = "AmbilAgen AI(Pengguna)")
    @RequiresPermissions("sys:role:normal")
    public Result<List<AgentChatHistoryUserVO>> getRecentlyFiftyByAgentId(
            @PathVariable("id") String id) {
 // AmbilPengguna
        UserDetail user = SecurityUser.getUser();

 // Izin
        if (!agentService.checkAgentPermission(id, user.getId())) {
 return new Result<List<AgentChatHistoryUserVO>>().error("IzinAgen AI");
        }

 // Cari
        List<AgentChatHistoryUserVO> data = agentChatHistoryService.getRecentlyFiftyByAgentId(id);
        return new Result<List<AgentChatHistoryUserVO>>().ok(data);
    }

    @GetMapping("/{id}/chat-history/audio")
 @Operation(summary = "AmbilAudio")
    @RequiresPermissions("sys:role:normal")
    public Result<String> getContentByAudioId(
            @PathVariable("id") String id) {
        requireAudioPermission(id);
 // Cari
        String data = agentChatHistoryService.getContentByAudioId(id);
        return new Result<String>().ok(data);
    }

    @PostMapping("/audio/{audioId}")
 @Operation(summary = "AmbilAudioUnduhID")
    @RequiresPermissions("sys:role:normal")
    public Result<String> getAudioId(@PathVariable("audioId") String audioId) {
        requireAudioPermission(audioId);
        byte[] audioData = agentChatAudioService.getAudio(audioId);
        if (audioData == null) {
 return new Result<String>().error("Audiotidak ditemukan");
        }
        String uuid = UUID.randomUUID().toString();
        redisUtils.set(RedisKeys.getAgentAudioIdKey(uuid), audioId, AUDIO_PLAY_TOKEN_EXPIRE_SECONDS);
        return new Result<String>().ok(uuid);
    }

    @GetMapping("/play/{uuid}")
 @Operation(summary = "Audio")
    public ResponseEntity<byte[]> playAudio(@PathVariable("uuid") String uuid) {

        String audioId = (String) redisUtils.get(RedisKeys.getAgentAudioIdKey(uuid));
        if (StringUtils.isBlank(audioId)) {
            return ResponseEntity.notFound().build();
        }

        byte[] audioData = agentChatAudioService.getAudio(audioId);
        if (audioData == null) {
            return ResponseEntity.notFound().build();
        }
        redisUtils.delete(RedisKeys.getAgentAudioIdKey(uuid));
        return ResponseEntity.ok()
                .contentType(MediaType.APPLICATION_OCTET_STREAM)
                .header(HttpHeaders.CONTENT_DISPOSITION, "attachment; filename=\"play.wav\"")
                .body(audioData);
    }

    @PostMapping("/tag")
 @Operation(summary = "Buat")
    @RequiresPermissions("sys:role:normal")
    public Result<AgentTagEntity> createTag(@RequestBody Map<String, String> params) {
        String tagName = params.get("tagName");
        if (StringUtils.isBlank(tagName)) {
 return new Result<AgentTagEntity>().error("Namatidak boleh kosong");
        }
        AgentTagEntity tag = agentTagService.saveTag(tagName);
        return new Result<AgentTagEntity>().ok(tag);
    }

    @GetMapping("/tag/list")
 @Operation(summary = "AmbilDaftar")
    @RequiresPermissions("sys:role:normal")
    public Result<List<AgentTagDTO>> getAllTags() {
        List<AgentTagDTO> tags = agentTagService.getAllTags();
        return new Result<List<AgentTagDTO>>().ok(tags);
    }

    @DeleteMapping("/tag/{id}")
 @Operation(summary = "Hapus")
    @RequiresPermissions("sys:role:normal")
    public Result<Void> deleteTag(@PathVariable String id) {
        agentTagService.deleteTag(id);
        return new Result<Void>().ok(null);
    }

    @GetMapping("/{id}/tags")
 @Operation(summary = "AmbilAgen AI")
    @RequiresPermissions("sys:role:normal")
    public Result<List<AgentTagDTO>> getAgentTags(@PathVariable String id) {
        requireAgentPermission(id);
        List<AgentTagDTO> tags = agentTagService.getTagsByAgentId(id);
        return new Result<List<AgentTagDTO>>().ok(tags);
    }

    @PutMapping("/{id}/tags")
 @Operation(summary = "SimpanAgen AI")
    @RequiresPermissions("sys:role:normal")
    public Result<Void> saveAgentTags(@PathVariable String id, @RequestBody Map<String, Object> params) {
        requireAgentPermission(id);
        List<String> tagIds = JsonUtils.toList(params.get("tagIds"), String.class);
        List<String> tagNames = JsonUtils.toList(params.get("tagNames"), String.class);
        AgentUpdateDTO dto = new AgentUpdateDTO();
        dto.setTagIds(tagIds);
        dto.setTagNames(tagNames);
        agentService.updateAgentById(id, dto);
        return new Result<Void>().ok(null);
    }

}
