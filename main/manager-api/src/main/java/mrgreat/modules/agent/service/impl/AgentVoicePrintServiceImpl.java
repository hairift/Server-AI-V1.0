package mrgreat.modules.agent.service.impl;

import java.net.URI;
import java.net.URISyntaxException;
import java.util.List;
import java.util.concurrent.Executor;
import java.util.stream.Collectors;

import org.apache.commons.lang3.StringUtils;
import org.springframework.beans.factory.annotation.Qualifier;
import org.springframework.core.io.ByteArrayResource;
import org.springframework.http.HttpEntity;
import org.springframework.http.HttpHeaders;
import org.springframework.http.HttpMethod;
import org.springframework.http.HttpStatus;
import org.springframework.http.MediaType;
import org.springframework.http.ResponseEntity;
import org.springframework.stereotype.Service;
import org.springframework.transaction.support.TransactionTemplate;
import org.springframework.util.LinkedMultiValueMap;
import org.springframework.util.MultiValueMap;
import org.springframework.web.client.RestTemplate;

import com.baomidou.mybatisplus.core.conditions.query.LambdaQueryWrapper;
import com.baomidou.mybatisplus.spring.repository.CrudRepository;

import lombok.extern.slf4j.Slf4j;
import mrgreat.common.constant.Constant;
import mrgreat.common.exception.ErrorCode;
import mrgreat.common.exception.RenException;
import mrgreat.common.utils.ConvertUtils;
import mrgreat.common.utils.JsonUtils;
import mrgreat.modules.agent.dao.AgentVoicePrintDao;
import mrgreat.modules.agent.dto.AgentVoicePrintSaveDTO;
import mrgreat.modules.agent.dto.AgentVoicePrintUpdateDTO;
import mrgreat.modules.agent.dto.IdentifyVoicePrintResponse;
import mrgreat.modules.agent.entity.AgentVoicePrintEntity;
import mrgreat.modules.agent.service.AgentChatAudioService;
import mrgreat.modules.agent.service.AgentChatHistoryService;
import mrgreat.modules.agent.service.AgentVoicePrintService;
import mrgreat.modules.agent.vo.AgentVoicePrintVO;
import mrgreat.modules.sys.service.SysParamsService;

/**
 * @author zjy
 */
@Service
@Slf4j
public class AgentVoicePrintServiceImpl extends CrudRepository<AgentVoicePrintDao, AgentVoicePrintEntity>
        implements AgentVoicePrintService {
    private final AgentChatAudioService agentChatAudioService;
    private final RestTemplate restTemplate;
    private final SysParamsService sysParamsService;
    private final AgentChatHistoryService agentChatHistoryService;
 // Springboot
    private final TransactionTemplate transactionTemplate;
 // 
    private final Double RECOGNITION = 0.5;
    private final Executor taskExecutor;

    public AgentVoicePrintServiceImpl(AgentChatAudioService agentChatAudioService, RestTemplate restTemplate,
                                      SysParamsService sysParamsService, AgentChatHistoryService agentChatHistoryService,
                                      TransactionTemplate transactionTemplate, @Qualifier("taskExecutor") Executor taskExecutor) {
        this.agentChatAudioService = agentChatAudioService;
        this.restTemplate = restTemplate;
        this.sysParamsService = sysParamsService;
        this.agentChatHistoryService = agentChatHistoryService;
        this.transactionTemplate = transactionTemplate;
        this.taskExecutor = taskExecutor;
    }

    @Override
    public boolean insert(AgentVoicePrintSaveDTO dto) {
 // AmbilAudioData
        ByteArrayResource resource = getVoicePrintAudioWAV(dto.getAgentId(), dto.getAudioId());
 // Daftar
        IdentifyVoicePrintResponse response = identifyVoicePrint(dto.getAgentId(), resource);
        if (response != null && response.getScore() > RECOGNITION) {
 // IDCariPengguna
            AgentVoicePrintEntity existingVoicePrint = baseMapper.selectById(response.getSpeakerId());
 String existingUserName = existingVoicePrint != null ? existingVoicePrint.getSourceName() : "Tidak diketahuiPengguna";
            throw new RenException(ErrorCode.VOICEPRINT_ALREADY_REGISTERED, existingUserName);
        }
        AgentVoicePrintEntity entity = ConvertUtils.sourceToTarget(dto, AgentVoicePrintEntity.class);
 // Aktifkan
        return Boolean.TRUE.equals(transactionTemplate.execute(status -> {
            try {
 // Simpan
                int row = baseMapper.insert(entity);
 // Data, Data1, Simpan
                if (row != 1) {
 status.setRollbackOnly(); // 
                    return false;
                }
 // KirimDaftarPermintaan
                registerVoicePrint(entity.getId(), resource);
                return true;
            } catch (RenException e) {
 status.setRollbackOnly(); // 
                throw e;
            } catch (Exception e) {
 status.setRollbackOnly(); // 
 log.error("SimpanKesalahan: {}", e.getMessage());
                throw new RenException(ErrorCode.VOICE_PRINT_SAVE_ERROR);
            }
        }));
    }

    @Override
    public boolean delete(Long userId, String voicePrintId) {
 // Aktifkan
        boolean b = Boolean.TRUE.equals(transactionTemplate.execute(status -> {
            try {
 // Hapus,MasukPenggunaAgen AI
                int row = baseMapper.delete(new LambdaQueryWrapper<AgentVoicePrintEntity>()
                        .eq(AgentVoicePrintEntity::getId, voicePrintId)
                        .eq(AgentVoicePrintEntity::getCreator, userId));
                if (row != 1) {
 status.setRollbackOnly(); // 
                    return false;
                }

                return true;
            } catch (Exception e) {
 status.setRollbackOnly(); // 
 log.error("HapusKesalahan: {}", e.getMessage());
                throw new RenException(ErrorCode.VOICEPRINT_DELETE_ERROR);
            }
        }));
 // DataDataHapusBerhasilHapusData
        if(b){
            taskExecutor.execute(()-> {
                try {
                    cancelVoicePrint(voicePrintId);
                }catch (RuntimeException e) {
 log.error("HapusKesalahan: {}, id: {}", e.getMessage(),voicePrintId);
                }
            });
        }
        return b;
    }

    @Override
    public List<AgentVoicePrintVO> list(Long userId, String agentId) {
 // MasukPenggunaAgen AIData
        List<AgentVoicePrintEntity> list = baseMapper.selectList(new LambdaQueryWrapper<AgentVoicePrintEntity>()
                .eq(AgentVoicePrintEntity::getAgentId, agentId)
                .eq(AgentVoicePrintEntity::getCreator, userId));
        return list.stream().map(entity -> {
 // AgentVoicePrintVOTipe
            return ConvertUtils.sourceToTarget(entity, AgentVoicePrintVO.class);
        }).toList();

    }

    @Override
    public boolean update(Long userId, AgentVoicePrintUpdateDTO dto) {
        AgentVoicePrintEntity agentVoicePrintEntity = baseMapper
                .selectOne(new LambdaQueryWrapper<AgentVoicePrintEntity>()
                        .eq(AgentVoicePrintEntity::getId, dto.getId())
                        .eq(AgentVoicePrintEntity::getCreator, userId));
        if (agentVoicePrintEntity == null) {
            return false;
        }
 // AmbilAudioId
        String audioId = dto.getAudioId();
 // AmbilAgen AIid
        String agentId = agentVoicePrintEntity.getAgentId();
        ByteArrayResource resource;
 // audioId, audioIdSimpanAudioid, AmbilAudioData
        if (!StringUtils.isEmpty(audioId) && !audioId.equals(agentVoicePrintEntity.getAudioId())) {
            resource = getVoicePrintAudioWAV(agentId, audioId);

 // Daftar
            IdentifyVoicePrintResponse response = identifyVoicePrint(agentId, resource);
 // RECOGNITION
            if (response != null && response.getScore() > RECOGNITION) {
 // idUbahid, id, Daftar, Ubah
                if (!response.getSpeakerId().equals(dto.getId())) {
 // IDCariPengguna
                    AgentVoicePrintEntity existingVoicePrint = baseMapper.selectById(response.getSpeakerId());
 String existingUserName = existingVoicePrint != null ? existingVoicePrint.getSourceName() : "Tidak diketahuiPengguna";
                    throw new RenException(ErrorCode.VOICEPRINT_UPDATE_NOT_ALLOWED, existingUserName);
                }
            }
        } else {
            resource = null;
        }
 // Aktifkan
        return Boolean.TRUE.equals(transactionTemplate.execute(status -> {
            try {
                AgentVoicePrintEntity entity = ConvertUtils.sourceToTarget(dto, AgentVoicePrintEntity.class);
                int row = baseMapper.updateById(entity);
                if (row != 1) {
 status.setRollbackOnly(); // 
                    return false;
                }
                if (resource != null) {
                    String id = entity.getId();
 // id
                    cancelVoicePrint(id);
 // KirimDaftarPermintaan
                    registerVoicePrint(id, resource);
                }
                return true;
            } catch (RenException e) {
 status.setRollbackOnly(); // 
                throw e;
            } catch (Exception e) {
 status.setRollbackOnly(); // 
 log.error("UbahKesalahan: {}", e.getMessage());
                throw new RenException(ErrorCode.VOICEPRINT_UPDATE_ADMIN_ERROR);
            }
        }));
    }

    /**
 * AmbilURI
     *
 * @return URI
     */
    private URI getVoicePrintURI() {
 // AmbilAlamat
        String voicePrint = sysParamsService.getValue(Constant.SERVER_VOICE_PRINT, true);
        try {
            return new URI(voicePrint);
        } catch (URISyntaxException e) {
 log.error("PathFormatPath: {}, \nKesalahan:{}", voicePrint, e.getMessage());
                throw new RenException(ErrorCode.VOICEPRINT_API_URI_ERROR);
        }
    }

    /**
 * AmbilAlamatPath
     * 
 * @param uri Alamaturi
 * @return Path
     */
    private String getBaseUrl(URI uri) {
        String protocol = uri.getScheme();
        String host = uri.getHost();
        int port = uri.getPort();
        if (port == -1) {
            return "%s://%s".formatted(protocol, host);
        } else {
            return "%s://%s:%s".formatted(protocol, host, port);
        }
    }

    /**
 * AmbilVerifikasiAuthorization
     *
 * @param uri Alamaturi
 * @return Authorization
     */
    private String getAuthorization(URI uri) {
 // AmbilParameter
        String query = uri.getQuery();
 // AmbilaesKunci API
        String str = "key=";
        return "Bearer " + query.substring(query.indexOf(str) + str.length());
    }

    /**
 * AmbilAudioData
     *
 * @param audioId AudioId
 * @return AudioData
     */
    private ByteArrayResource getVoicePrintAudioWAV(String agentId, String audioId) {
 // AudioAgen AI
        boolean b = agentChatHistoryService.isAudioOwnedByAgent(audioId, agentId);
        if (!b) {
            throw new RenException(ErrorCode.VOICEPRINT_AUDIO_NOT_BELONG_AGENT);
        }
 // AmbilAudioData
        byte[] audio = agentChatAudioService.getAudio(audioId);
 // AudioData
        if (audio == null || audio.length == 0) {
            throw new RenException(ErrorCode.VOICEPRINT_AUDIO_EMPTY);
        }
 // , 
        return new ByteArrayResource(audio) {
            @Override
            public String getFilename() {
 return "VoicePrint.WAV"; // Berkas
            }
        };
    }

    /**
 * KirimDaftarhttpPermintaan
     * 
 * @param id id
 * @param resource Audio
     */
    private void registerVoicePrint(String id, ByteArrayResource resource) {
 // ProsesAlamat, Ambil
        URI uri = getVoicePrintURI();
        String baseUrl = getBaseUrl(uri);
        String requestUrl = baseUrl + "/voiceprint/register";
 // BuatPermintaan
        MultiValueMap<String, Object> body = new LinkedMultiValueMap<>();
        body.add("speaker_id", id);
        body.add("file", resource);

 // BuatPermintaan
        HttpHeaders headers = new HttpHeaders();
        headers.set("Authorization", getAuthorization(uri));
        headers.setContentType(MediaType.MULTIPART_FORM_DATA);
 // BuatPermintaan
        HttpEntity<MultiValueMap<String, Object>> requestEntity = new HttpEntity<>(body, headers);
 // Kirim POST Permintaan
        ResponseEntity<String> response = restTemplate.postForEntity(requestUrl, requestEntity, String.class);

        if (response.getStatusCode() != HttpStatus.OK) {
 log.error("DaftarGagal,PermintaanPath: {}", requestUrl);
            throw new RenException(ErrorCode.VOICEPRINT_REGISTER_REQUEST_ERROR);
        }
 // Respons
        String responseBody = response.getBody();
        if (responseBody == null || !responseBody.contains("true")) {
 log.error("DaftarGagal,PermintaanProsesGagal: {}", responseBody == null ? "" : responseBody);
            throw new RenException(ErrorCode.VOICEPRINT_REGISTER_PROCESS_ERROR);
        }
    }

    /**
 * KirimPermintaan
     * 
 * @param voicePrintId id
     */
    private void cancelVoicePrint(String voicePrintId) {
        URI uri = getVoicePrintURI();
        String baseUrl = getBaseUrl(uri);
        String requestUrl = baseUrl + "/voiceprint/" + voicePrintId;
 // BuatPermintaan
        HttpHeaders headers = new HttpHeaders();
        headers.set("Authorization", getAuthorization(uri));
 // BuatPermintaan
        HttpEntity<MultiValueMap<String, Object>> requestEntity = new HttpEntity<>(headers);

 // Kirim POST Permintaan
        ResponseEntity<String> response = restTemplate.exchange(requestUrl, HttpMethod.DELETE, requestEntity,
                String.class);
        if (response.getStatusCode() != HttpStatus.OK) {
 log.error("Gagal,PermintaanPath: {}", requestUrl);
            throw new RenException(ErrorCode.VOICEPRINT_UNREGISTER_REQUEST_ERROR);
        }
 // Respons
        String responseBody = response.getBody();
        if (responseBody == null || !responseBody.contains("true")) {
 log.error("Gagal,PermintaanProsesGagal: {}", responseBody == null ? "" : responseBody);
            throw new RenException(ErrorCode.VOICEPRINT_UNREGISTER_PROCESS_ERROR);
        }
    }

    /**
 * KirimhttpPermintaan
     * 
 * @param agentId Agen AIid
 * @param resource Audio
 * @return Data
     */
    private IdentifyVoicePrintResponse identifyVoicePrint(String agentId, ByteArrayResource resource) {

 // AmbilAgen AIDaftar
        List<AgentVoicePrintEntity> agentVoicePrintList = baseMapper
                .selectList(new LambdaQueryWrapper<AgentVoicePrintEntity>()
                        .select(AgentVoicePrintEntity::getId)
                        .eq(AgentVoicePrintEntity::getAgentId, agentId));

 // 0, DaftarPermintaan
        if (agentVoicePrintList.isEmpty()) {
            return null;
        }
 // ProsesAlamat, Ambil
        URI uri = getVoicePrintURI();
        String baseUrl = getBaseUrl(uri);
        String requestUrl = baseUrl + "/voiceprint/identify";
 // BuatPermintaan
        MultiValueMap<String, Object> body = new LinkedMultiValueMap<>();

 // Buatspeaker_idParameter
        String speakerIds = agentVoicePrintList.stream()
                .map(AgentVoicePrintEntity::getId)
                .collect(Collectors.joining(","));
        body.add("speaker_ids", speakerIds);
        body.add("file", resource);

 // BuatPermintaan
        HttpHeaders headers = new HttpHeaders();
        headers.set("Authorization", getAuthorization(uri));
        headers.setContentType(MediaType.MULTIPART_FORM_DATA);
 // BuatPermintaan
        HttpEntity<MultiValueMap<String, Object>> requestEntity = new HttpEntity<>(body, headers);
 // Kirim POST Permintaan
        ResponseEntity<String> response = restTemplate.postForEntity(requestUrl, requestEntity, String.class);

        if (response.getStatusCode() != HttpStatus.OK) {
 log.error("Sidik Suara (Voiceprint)Permintaan gagal,PermintaanPath: {}", requestUrl);
            throw new RenException(ErrorCode.VOICEPRINT_IDENTIFY_REQUEST_ERROR);
        }
 // Respons
        String responseBody = response.getBody();
        if (responseBody != null) {
            return JsonUtils.parseObject(responseBody, IdentifyVoicePrintResponse.class);
        }
        return null;
    }
}
