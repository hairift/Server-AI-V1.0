package mrgreat.modules.sys.dto;

import lombok.Data;
import mrgreat.modules.sys.enums.ServerActionEnum;

import java.util.Map;

/**
 * DTO
 */
@Data
public class ServerActionPayloadDTO
{
    /**
 * Tipe(Konsol Web MrGreatserver)
    */
    private String type;
    /**
 * 
    */
    private ServerActionEnum action;
    /**
 * 
    */
    private Map<String, Object> content;

    public static ServerActionPayloadDTO build(ServerActionEnum action, Map<String, Object> content) {
        ServerActionPayloadDTO serverActionPayloadDTO = new ServerActionPayloadDTO();
        serverActionPayloadDTO.setAction(action);
        serverActionPayloadDTO.setContent(content);
        serverActionPayloadDTO.setType("server");
        return serverActionPayloadDTO;
    }
 // 
    private ServerActionPayloadDTO() {}
}
