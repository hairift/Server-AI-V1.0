package mrgreat.modules.agent.service;

import java.util.List;

import mrgreat.modules.agent.dto.AgentVoicePrintSaveDTO;
import mrgreat.modules.agent.dto.AgentVoicePrintUpdateDTO;
import mrgreat.modules.agent.vo.AgentVoicePrintVO;

/**
 * Agen AIProsesservice
 *
 * @author zjy
 */
public interface AgentVoicePrintService {
    /**
 * Agen AI
     *
 * @param dto SimpanAgen AIData
 * @return T:Berhasil F: Gagal
     */
    boolean insert(AgentVoicePrintSaveDTO dto);

    /**
 * HapusAgen AI
     *
 * @param userId MasukPenggunaid
 * @param voicePrintId id
 * @return Berhasil T:Berhasil F: Gagal
     */
    boolean delete(Long userId, String voicePrintId);

    /**
 * AmbilAgen AIData
     *
 * @param userId MasukPenggunaid
 * @param agentId Agen AIid
 * @return Data
     */
    List<AgentVoicePrintVO> list(Long userId, String agentId);

    /**
 * PerbaruiAgen AIData
     *
 * @param userId MasukPenggunaid
 * @param dto UbahData
 * @return Berhasil T:Berhasil F: Gagal
     */
    boolean update(Long userId, AgentVoicePrintUpdateDTO dto);

}
