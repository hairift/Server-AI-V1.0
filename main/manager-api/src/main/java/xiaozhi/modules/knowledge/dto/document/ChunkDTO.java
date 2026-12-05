package xiaozhi.modules.knowledge.dto.document;

import lombok.*;
import io.swagger.v3.oas.annotations.media.Schema;
import java.io.Serializable;
import java.util.List;
import com.fasterxml.jackson.annotation.JsonProperty;
import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import jakarta.validation.constraints.*;

/**
 * DTO
 */
@Schema(description = " DTO")
@JsonIgnoreProperties(ignoreUnknown = true)
public class ChunkDTO {

    /**
 * TambahPermintaanParameter
     */
    @Data
    @Builder
    @NoArgsConstructor
    @AllArgsConstructor
 @Schema(description = "TambahPermintaanParameter")
    @JsonIgnoreProperties(ignoreUnknown = true)
    public static class AddReq implements Serializable {
        private static final long serialVersionUID = 1L;

 @Schema(description = "", requiredMode = Schema.RequiredMode.REQUIRED)
 @NotBlank(message = "tidak boleh kosong")
        private String content;

 @Schema(description = "Daftar")
        @JsonProperty("important_keywords")
        private List<String> importantKeywords;

 @Schema(description = "Daftar")
        private List<String> questions;
    }

    /**
 * PerbaruiPermintaanParameter
     */
    @Data
    @Builder
    @NoArgsConstructor
    @AllArgsConstructor
 @Schema(description = "PerbaruiPermintaanParameter")
    @JsonIgnoreProperties(ignoreUnknown = true)
    public static class UpdateReq implements Serializable {
        private static final long serialVersionUID = 1L;

 @Schema(description = "")
        private String content;

 @Schema(description = "PerbaruiDaftar (Daftar)")
        @JsonProperty("important_keywords")
        private List<String> importantKeywords;

 @Schema(description = "Aktif/Nonaktif (true: Aktif, false: Nonaktif)")
        private Boolean available;
    }

    /**
 * AmbilDaftarPermintaanParameter
     */
    @Data
    @Builder
    @NoArgsConstructor
    @AllArgsConstructor
 @Schema(description = "AmbilDaftarPermintaanParameter")
    @JsonIgnoreProperties(ignoreUnknown = true)
    public static class ListReq implements Serializable {
        private static final long serialVersionUID = 1L;

 @Schema(description = " (Default 1)")
        private Integer page;

 @Schema(description = " (Default 30)")
        @JsonProperty("page_size")
        private Integer pageSize;

 @Schema(description = " ()")
        private String keywords;

 @Schema(description = " ID")
        private String id;
    }

    /**
 * HapusPermintaanParameter
     */
    @Data
    @Builder
    @NoArgsConstructor
    @AllArgsConstructor
 @Schema(description = "HapusPermintaanParameter")
    @JsonIgnoreProperties(ignoreUnknown = true)
    public static class RemoveReq implements Serializable {
        private static final long serialVersionUID = 1L;

 @Schema(description = " ID Daftar", requiredMode = Schema.RequiredMode.REQUIRED)
        @JsonProperty("chunk_ids")
 @NotEmpty(message = "IDDaftartidak boleh kosong")
        private List<String> chunkIds;
    }

    /**
 * Dokumen VO
     */
    @Data
    @Builder
    @NoArgsConstructor
    @AllArgsConstructor
 @Schema(description = "Dokumen")
    @JsonIgnoreProperties(ignoreUnknown = true)
    public static class InfoVO implements Serializable {
        private static final long serialVersionUID = 1L;

 @Schema(description = " ID ( document_id + )", requiredMode = Schema.RequiredMode.REQUIRED)
        private String id;

 @Schema(description = "Teks ()", requiredMode = Schema.RequiredMode.REQUIRED)
        private String content;

 @Schema(description = "Dokumen ID", requiredMode = Schema.RequiredMode.REQUIRED)
        @JsonProperty("document_id")
        private String documentId;

 @Schema(description = "DokumenNama / ")
        @JsonProperty("docnm_kwd")
        private String docnmKwd;

 @Schema(description = "Daftar ()")
        @JsonProperty("important_keywords")
        private List<String> importantKeywords;

 @Schema(description = "Daftar ( Q&A )")
        private List<String> questions;

 @Schema(description = " ID")
        @JsonProperty("image_id")
        private String imageId;

 @Schema(description = "Basis Pengetahuan ID")
        @JsonProperty("dataset_id")
        private String datasetId;

 @Schema(description = " (true: , false: Nonaktif)")
        private Boolean available;

 @Schema(description = "Daftar (RAGFlow, [[start, end, filename]])")
        private List<List<Object>> positions;

 @Schema(description = "Token ID Daftar")
        @JsonProperty("token")
        private List<Integer> token;
    }

    /**
 * DaftarRespons
     */
    @Data
    @Builder
    @NoArgsConstructor
    @AllArgsConstructor
 @Schema(description = "DaftarRespons")
    @JsonIgnoreProperties(ignoreUnknown = true)
    public static class ListVO implements Serializable {
        private static final long serialVersionUID = 1L;

 @Schema(description = "Daftar")
        private List<InfoVO> chunks;

 @Schema(description = "Dokumen")
        private DocumentDTO.InfoVO doc;

 @Schema(description = "")
        private Long total;
    }
}
