package xiaozhi.modules.knowledge.dto;

import java.io.Serial;
import java.io.Serializable;
import java.util.Date;

import io.swagger.v3.oas.annotations.media.Schema;
import lombok.Data;

@Data
@Schema(description = "Basis PengetahuanBasis Pengetahuan")
public class KnowledgeBaseDTO implements Serializable {

    @Serial
    private static final long serialVersionUID = 1L;

 @Schema(description = "")
    private String id;

 @Schema(description = "Basis PengetahuanID")
    private String datasetId;

 @Schema(description = "RAGKonfigurasi ModelID")
    private String ragModelId;

 @Schema(description = "Basis PengetahuanNama")
    private String name;

 @Schema(description = "Basis Pengetahuan(Base64)")
    private String avatar;

 @Schema(description = "Basis PengetahuanDeskripsi")
    private String description;

 @Schema(description = "Nama")
    private String embeddingModel;

 @Schema(description = "Izin: me/team")
    private String permission;

 @Schema(description = "")
    private String chunkMethod;

 @Schema(description = "UraiKonfigurasi(JSON String)")
    private String parserConfig;

 @Schema(description = "")
    private Long chunkCount;

 @Schema(description = "Token")
    private Long tokenNum;

 @Schema(description = "Status(0:Nonaktif 1:Aktif)")
    private Integer status;

 @Schema(description = "Buat")
    private Long creator;

 @Schema(description = "BuatWaktu")
    private Date createdAt;

 @Schema(description = "Perbarui")
    private Long updater;

 @Schema(description = "PerbaruiWaktu")
    private Date updatedAt;

 @Schema(description = "Dokumen")
    private Integer documentCount;

 @Schema(description = "Pengecualian")
    private String errorMessage;
}