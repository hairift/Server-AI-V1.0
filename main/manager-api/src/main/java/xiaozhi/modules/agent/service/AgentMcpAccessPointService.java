package xiaozhi.modules.agent.service;


import java.util.List;

/**
 * Agen AIMcpProsesservice
 *
 * @author zjy
 */
public interface AgentMcpAccessPointService {
    /**
 * AmbilAgen AImcpAlamat
 * @param id Agen AIid
 * @return mcpAlamat
     */
   String getAgentMcpAccessAddress(String id);

    /**
 * AmbilAgen AImcpDaftar
 * @param id Agen AIid
 * @return Daftar
     */
   List<String> getAgentMcpToolsList(String id);
}
