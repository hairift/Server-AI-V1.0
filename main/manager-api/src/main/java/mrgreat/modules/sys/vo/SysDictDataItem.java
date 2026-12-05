package mrgreat.modules.sys.vo;

import java.io.Serializable;

import io.swagger.v3.oas.annotations.media.Schema;
import lombok.Data;

/**
 * KamusDataVO
 */
@Data
@Schema(description = "KamusData")
public class SysDictDataItem implements Serializable {

 @Schema(description = "Kamus")
    private String name;

 @Schema(description = "Kamus")
    private String key;
}
