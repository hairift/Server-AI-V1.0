package xiaozhi.modules.voiceclone.service;

import java.util.List;
import java.util.Map;

import org.springframework.web.multipart.MultipartFile;

import xiaozhi.common.page.PageData;
import xiaozhi.common.service.BaseService;
import xiaozhi.modules.voiceclone.dto.VoiceCloneDTO;
import xiaozhi.modules.voiceclone.dto.VoiceCloneResponseDTO;
import xiaozhi.modules.voiceclone.entity.VoiceCloneEntity;

/**
 * 
 */
public interface VoiceCloneService extends BaseService<VoiceCloneEntity> {

    /**
 * Cari
     */
    PageData<VoiceCloneEntity> page(Map<String, Object> params);

    /**
 * Simpan
     */
    void save(VoiceCloneDTO dto);

    /**
 * Hapus
     */
    void delete(String[] ids);

    /**
 * PenggunaIDCariDaftar
     * 
 * @param userId PenggunaID
 * @return Daftar
     */
    List<VoiceCloneEntity> getByUserId(Long userId);

    /**
 * CariNamaPenggunaNamaDaftar
     */
    PageData<VoiceCloneResponseDTO> pageWithNames(Map<String, Object> params);

    /**
 * IDCariNamaPenggunaNama
     */
    VoiceCloneResponseDTO getByIdWithNames(String id);

    /**
 * PenggunaIDCariNamaDaftar
     */
    List<VoiceCloneResponseDTO> getByUserIdWithNames(Long userId);

    /**
 * UnggahAudioBerkas
     */
    void uploadVoice(String id, MultipartFile voiceFile) throws Exception;

    /**
 * PerbaruiNama
     */
    void updateName(String id, String name);

    /**
 * AmbilAudioData
     */
    byte[] getVoiceData(String id);

    /**
 * Audio, 
     * 
 * @param cloneId ID
     */
    void cloneAudio(String cloneId);
}
