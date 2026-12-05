package mrgreat.modules.agent.service;

import mrgreat.common.page.PageData;
import mrgreat.common.service.BaseService;
import mrgreat.modules.agent.dto.AgentSnapshotPageDTO;
import mrgreat.modules.agent.entity.AgentSnapshotEntity;
import mrgreat.modules.agent.vo.AgentSnapshotVO;

public interface AgentSnapshotService extends BaseService<AgentSnapshotEntity> {
    void createSnapshot(String agentId, String source);

    PageData<AgentSnapshotVO> page(String agentId, AgentSnapshotPageDTO params);

    AgentSnapshotVO getSnapshot(String agentId, String snapshotId);

    void restoreSnapshot(String agentId, String snapshotId, String currentStateToken);

    void deleteSnapshot(String agentId, String snapshotId);

    Integer getCurrentVersionNo(String agentId);

    void deleteByAgentId(String agentId);

    long redactLegacySnapshots();
}
