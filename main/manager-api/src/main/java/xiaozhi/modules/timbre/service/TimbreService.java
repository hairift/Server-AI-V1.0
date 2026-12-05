package xiaozhi.modules.timbre.service;

import java.util.List;

import xiaozhi.common.page.PageData;
import xiaozhi.common.service.BaseService;
import xiaozhi.modules.model.dto.VoiceDTO;
import xiaozhi.modules.timbre.dto.TimbreDataDTO;
import xiaozhi.modules.timbre.dto.TimbrePageDTO;
import xiaozhi.modules.timbre.entity.TimbreEntity;
import xiaozhi.modules.timbre.vo.TimbreDetailsVO;

/**
 * Suara
 * 
 * @author zjy
 * @since 2025-3-21
 */
public interface TimbreService extends BaseService<TimbreEntity> {
    /**
 * AmbilSuarattsSuara
     * 
 * @param dto Parameter
 * @return SuaraDaftarData
     */
    PageData<TimbreDetailsVO> page(TimbrePageDTO dto);

    /**
 * AmbilSuaraidDetail
     * 
 * @param timbreId Suaraid
 * @return Suara
     */
    TimbreDetailsVO get(String timbreId);

    /**
 * SimpanSuara
     * 
 * @param dto SimpanData
     */
    void save(TimbreDataDTO dto);

    /**
 * SimpanSuara
     * 
 * @param timbreId Ubahid
 * @param dto UbahData
     */
    void update(String timbreId, TimbreDataDTO dto);

    /**
 * HapusSuara
     * 
 * @param ids HapusSuaraidDaftar
     */
    void delete(String[] ids);

    List<VoiceDTO> getVoiceNames(String ttsModelId, String voiceName);

    /**
 * AmbilSuaraSuaraKonfigurasiBahasa. 
     *
 * @param id SuaraID
 * @return DefaultBahasa; Suaratidak ditemukanbelum dikonfigurasiBahasanull
     */
    String getDefaultLanguageById(String id);

    /**
 * IDAmbilSuaraNama
     * 
 * @param id SuaraID
 * @return SuaraNama
     */
    String getTimbreNameById(String id);

    /**
 * SuaraAmbilSuara
     * 
 * @param ttsModelId SuaraID
 * @param voiceCode Suara
 * @return Suara
     */
    VoiceDTO getByVoiceCode(String ttsModelId, String voiceCode);
}
