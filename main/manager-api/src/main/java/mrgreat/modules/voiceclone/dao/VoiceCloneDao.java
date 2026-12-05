package mrgreat.modules.voiceclone.dao;

import java.util.List;

import org.apache.ibatis.annotations.Mapper;

import com.baomidou.mybatisplus.core.mapper.BaseMapper;

import mrgreat.modules.model.dto.VoiceDTO;
import mrgreat.modules.voiceclone.entity.VoiceCloneEntity;

/**
 * 
 */
@Mapper
public interface VoiceCloneDao extends BaseMapper<VoiceCloneEntity> {
    /**
 * AmbilPenggunaBerhasilSuaraDaftar
     * 
 * @param modelId ID
 * @param userId PenggunaID
 * @return BerhasilSuaraDaftar
     */
    List<VoiceDTO> getTrainSuccess(String modelId, Long userId);

}
