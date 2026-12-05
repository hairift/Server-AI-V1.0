package xiaozhi.modules.correctword.service;

import java.util.List;
import java.util.Map;

import xiaozhi.common.page.PageData;
import xiaozhi.modules.correctword.dto.CorrectWordFileCreateDTO;
import xiaozhi.modules.correctword.vo.CorrectWordFileVO;
import xiaozhi.modules.correctword.vo.CorrectWordSimpleVO;

public interface CorrectWordFileService {

    /**
 * BuatBerkas
     *
 * @param dto BuatParameter
 * @return BerkasVO
     */
    CorrectWordFileVO createFile(CorrectWordFileCreateDTO dto);

    /**
 * UbahBerkas()
     *
 * @param fileId BerkasID
 * @param dto UbahParameter
     */
    void updateFile(String fileId, CorrectWordFileCreateDTO dto);

    /**
 * AmbilPenggunaBerkasDaftar
     *
 * @param params Parameter
 * @return Data
     */
    PageData<CorrectWordFileVO> listFiles(Map<String, Object> params);

    /**
 * AmbilPenggunaBerkasDaftar(, )
     *
 * @return BerkasDaftar
     */
    List<CorrectWordFileVO> listAllFiles();

    /**
 * AmbilBerkas(Unduh)
     *
 * @param fileId BerkasID
 * @return Berkas
     */
    CorrectWordFileVO getFileContent(String fileId);

    /**
 * HapusBerkas
     *
 * @param fileId BerkasID
     */
    void deleteFile(String fileId);

    /**
 * HapusAgen AIBerkas(Berkas)
     *
 * @param agentId Agen AIID
     */
    void deleteMappingsByAgentId(String agentId);

    /**
 * AmbilAgen AI(, Perangkat)
     *
 * @param agentId Agen AIID
 * @return Daftar
     */
    List<CorrectWordSimpleVO> getAllItemsByAgentId(String agentId);

    /**
 * AmbilAgen AIBerkasIDDaftar
     *
 * @param agentId Agen AIID
 * @return BerkasIDDaftar
     */
    List<String> getAgentCorrectWordFileIds(String agentId);

    /**
 * SimpanAgen AIBerkas()
     *
 * @param agentId Agen AIID
 * @param fileIds BerkasIDDaftar
     */
    void saveAgentCorrectWords(String agentId, List<String> fileIds);

    /**
 * HapusBerkas
     *
 * @param fileIds BerkasIDDaftar
     */
    void batchDeleteFiles(List<String> fileIds);
}
