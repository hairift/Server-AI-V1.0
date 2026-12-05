package xiaozhi.modules.model.service;

import java.util.List;
import java.util.Map;

import xiaozhi.common.page.PageData;
import xiaozhi.common.service.BaseService;
import xiaozhi.modules.model.dto.LlmModelBasicInfoDTO;
import xiaozhi.modules.model.dto.ModelBasicInfoDTO;
import xiaozhi.modules.model.dto.ModelConfigBodyDTO;
import xiaozhi.modules.model.dto.ModelConfigDTO;
import xiaozhi.modules.model.entity.ModelConfigEntity;

public interface ModelConfigService extends BaseService<ModelConfigEntity> {

    List<ModelBasicInfoDTO> getModelCodeList(String modelType, String modelName);

    List<LlmModelBasicInfoDTO> getLlmModelCodeList(String modelName);

    PageData<ModelConfigDTO> getPageList(String modelType, String modelName, String page, String limit);

    ModelConfigDTO add(String modelType, String provideCode, ModelConfigBodyDTO modelConfigBodyDTO);

    ModelConfigDTO edit(String modelType, String provideCode, String id, ModelConfigBodyDTO modelConfigBodyDTO);

    void delete(String id);

    /**
 * IDAmbilNama
     * 
 * @param id ID
 * @return Nama
     */
    String getModelNameById(String id);

    /**
 * IDAmbilKonfigurasi Model
     * 
 * @param id ID
 * @return Konfigurasi Model
     */
    ModelConfigEntity getModelByIdFromCache(String id);

    /**
 * Default
     *
 * @param modelType Tipe
 * @param isDefault Default(1:, 0:)
     */
    void setDefaultModel(String modelType, int isDefault);

    /**
 * AmbilTTSDaftar
     *
 * @return TTSDaftar(idmodelName)
     */
    List<Map<String, Object>> getTtsPlatformList();

    /**
 * TipeAmbilAktifKonfigurasi Model
     *
 * @param modelType Tipe(: LLM, TTS, ASR)
 * @return AktifKonfigurasi ModelDaftar
     */
    List<ModelConfigEntity> getEnabledModelsByType(String modelType);
}
