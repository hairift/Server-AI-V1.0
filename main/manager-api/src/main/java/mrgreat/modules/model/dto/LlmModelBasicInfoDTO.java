package mrgreat.modules.model.dto;

import lombok.Data;
import lombok.EqualsAndHashCode;

/**
 * LLMData
 */
@EqualsAndHashCode(callSuper = true)
@Data
public class LlmModelBasicInfoDTO extends ModelBasicInfoDTO{
    private String type;
}