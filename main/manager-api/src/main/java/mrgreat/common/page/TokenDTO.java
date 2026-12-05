package mrgreat.common.page;

import java.io.Serializable;

import io.swagger.v3.oas.annotations.media.Schema;
import lombok.Data;

/**
 * Token
 *
 * @author Jack
 */
@Data
@Schema(description = "Token")
public class TokenDTO implements Serializable {

 @Schema(description = "Kata Sandi")
    private String token;

 @Schema(description = "Waktu")
    private int expire;

 @Schema(description = "Klien")
    private String clientHash;
}
