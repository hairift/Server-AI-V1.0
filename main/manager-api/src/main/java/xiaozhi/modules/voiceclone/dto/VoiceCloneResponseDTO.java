package xiaozhi.modules.voiceclone.dto;

import java.util.Date;

import io.swagger.v3.oas.annotations.media.Schema;
import lombok.Data;

/**
 * ResponsDTO
 * , NamaPenggunaNama
 */
@Data
@Schema(description = "ResponsDTO")
public class VoiceCloneResponseDTO {

 @Schema(description = "")
    private String id;

 @Schema(description = "Nama")
    private String name;

 @Schema(description = "id")
    private String modelId;

 @Schema(description = "Nama")
    private String modelName;

 @Schema(description = "id")
    private String voiceId;

 @Schema(description = "Bahasa")
    private String languages;

 @Schema(description = "PenggunaID(Pengguna)")
    private Long userId;

 @Schema(description = "PenggunaNama")
    private String userName;

 @Schema(description = "Status: 0 1 2Berhasil 3Gagal")
    private Integer trainStatus;

 @Schema(description = "Kesalahan")
    private String trainError;

 @Schema(description = "BuatWaktu")
    private Date createDate;

 @Schema(description = "AudioData")
    private Boolean hasVoice;
}