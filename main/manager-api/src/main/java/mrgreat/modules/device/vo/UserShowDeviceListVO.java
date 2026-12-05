package mrgreat.modules.device.vo;

import java.util.Date;

import com.fasterxml.jackson.annotation.JsonFormat;

import io.swagger.v3.oas.annotations.media.Schema;
import lombok.Data;

@Data
@Schema(description = "PenggunaPerangkatDaftarVO")
public class UserShowDeviceListVO {

 @Schema(description = "app")
    private String appVersion;

 @Schema(description = "PenggunaNama")
    private String bindUserName;

 @Schema(description = "Perangkat")
    private String deviceType;

 @Schema(description = "Perangkat(board)")
    private String board;

 @Schema(description = "Perangkat")
    private String id;

 @Schema(description = "macAlamat")
    private String macAddress;

 @Schema(description = "Perangkat")
    private String alias;

 @Schema(description = "Perbarui(0Tutup/1Aktifkan)")
    private Integer autoUpdate;

 @Schema(description = "Waktu")
    private String recentChatTime;

 @Schema(description = "KoneksiWaktu()", type = "string", example = "1783689702000")
    private Long lastConnectedAtTimestamp;

 @Schema(description = "Waktu()", type = "string", example = "1783689702000")
    private Long createDateTimestamp;

 @Schema(description = "Waktu(, Silakan createDateTimestamp)", deprecated = true)
    @JsonFormat(shape = JsonFormat.Shape.STRING, pattern = "yyyy-MM-dd HH:mm:ss", timezone = "UTC")
    private Date createDate;

}
