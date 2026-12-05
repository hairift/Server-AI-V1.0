package mrgreat.modules.agent.dao;

import org.apache.ibatis.annotations.Mapper;

import com.baomidou.mybatisplus.core.mapper.BaseMapper;

import mrgreat.modules.agent.entity.AgentChatAudioEntity;

/**
 * {@link AgentChatAudioEntity} Agen AIAudioDataDao
 *
 * @author Goody
 * @version 1.0, 2025/5/8
 * @since 1.0.0
 */
@Mapper
public interface AiAgentChatAudioDao extends BaseMapper<AgentChatAudioEntity> {
}