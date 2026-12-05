package mrgreat.modules.agent.dao;

import org.apache.ibatis.annotations.Mapper;
import mrgreat.common.dao.BaseDao;
import mrgreat.modules.agent.entity.AgentContextProviderEntity;

@Mapper
public interface AgentContextProviderDao extends BaseDao<AgentContextProviderEntity> {
}
