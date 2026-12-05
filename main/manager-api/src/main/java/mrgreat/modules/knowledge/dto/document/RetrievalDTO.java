package mrgreat.modules.knowledge.dto.document;

import lombok.*;
import io.swagger.v3.oas.annotations.media.Schema;
import java.io.Serializable;
import java.util.List;
import java.util.Map;
import com.fasterxml.jackson.annotation.JsonProperty;
import com.fasterxml.jackson.annotation.JsonInclude;
import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import jakarta.validation.constraints.*;

/**
 * Data DTO
 */
@Schema(description = "Data DTO")
@JsonIgnoreProperties(ignoreUnknown = true)
public class RetrievalDTO {

    /**
 * Dokumen (VO)
     */
    @Data
    @Builder
    @NoArgsConstructor
    @AllArgsConstructor
 @Schema(description = "Dokumen")
    @JsonIgnoreProperties(ignoreUnknown = true)
    public static class DocAggVO implements Serializable {
        private static final long serialVersionUID = 1L;

 @Schema(description = "DokumenNama")
        @JsonProperty("doc_name")
        private String docName;

 @Schema(description = "Dokumen ID")
        @JsonProperty("doc_id")
        private String docId;

 @Schema(description = "")
        private Integer count;
    }

    /**
 * PermintaanParameter
     */
    @Data
    @Builder
    @NoArgsConstructor
    @AllArgsConstructor
 @Schema(description = "PermintaanParameter")
    @JsonIgnoreProperties(ignoreUnknown = true)
    @JsonInclude(JsonInclude.Include.NON_NULL)
    public static class TestReq implements Serializable {
        private static final long serialVersionUID = 1L;

 @Schema(description = "Basis Pengetahuan ID Daftar", requiredMode = Schema.RequiredMode.REQUIRED)
        @JsonProperty("dataset_ids")
 @NotEmpty(message = "Basis PengetahuanIDDaftartidak boleh kosong")
        private List<String> datasetIds;

 @Schema(description = "Dokumen ID Daftar (, )")
        @JsonProperty("document_ids")
        private List<String> documentIds;

 @Schema(description = "", requiredMode = Schema.RequiredMode.REQUIRED)
 @NotBlank(message = "tidak boleh kosong")
        private String question;

 @Schema(description = " (Default 1)")
        private Integer page;

 @Schema(description = " (Default 10)")
        @JsonProperty("page_size")
        private Integer pageSize;

 @Schema(description = " (Default 0.2)")
        @JsonProperty("similarity_threshold")
        private Float similarityThreshold;

 @Schema(description = " (Default 0.3)")
        @JsonProperty("vector_similarity_weight")
        private Float vectorSimilarityWeight;

 @Schema(description = " Top K (Default 1024)")
        @JsonProperty("top_k")
        private Integer topK;

 @Schema(description = " ID")
        @JsonProperty("rerank_id")
        private String rerankId;

 @Schema(description = "")
        private Boolean highlight;

 @Schema(description = "Aktif")
        private Boolean keyword;

 @Schema(description = "BahasaDaftar ()")
        @JsonProperty("cross_languages")
        private List<String> crossLanguages;

 @Schema(description = "Data (JSON )")
        @JsonProperty("metadata_condition")
        private Map<String, Object> metadataCondition;
    }

    /**
 * Hasil (VO)
     */
    @Data
    @Builder
    @NoArgsConstructor
    @AllArgsConstructor
 @Schema(description = "Detail")
    @JsonIgnoreProperties(ignoreUnknown = true)
    public static class HitVO implements Serializable {
        private static final long serialVersionUID = 1L;

 @Schema(description = " ID", requiredMode = Schema.RequiredMode.REQUIRED)
        private String id;

 @Schema(description = "", requiredMode = Schema.RequiredMode.REQUIRED)
        private String content;

 @Schema(description = "Dokumen ID", requiredMode = Schema.RequiredMode.REQUIRED)
        @JsonProperty("document_id")
        private String documentId;

 @Schema(description = "Basis Pengetahuan ID")
        @JsonProperty("dataset_id")
        private String datasetId;

 @Schema(description = "DokumenNama")
        @JsonProperty("document_name")
        private String documentName;

 @Schema(description = "Dokumen")
        @JsonProperty("document_keyword")
        private String documentKeyword;

 @Schema(description = "", requiredMode = Schema.RequiredMode.REQUIRED)
        private Float similarity;

 @Schema(description = "")
        @JsonProperty("vector_similarity")
        private Float vectorSimilarity;

 @Schema(description = "")
        @JsonProperty("term_similarity")
        private Float termSimilarity;

 @Schema(description = "")
        private Integer index;

 @Schema(description = "")
        private String highlight;

 @Schema(description = "Daftar")
        @JsonProperty("important_keywords")
        private List<String> importantKeywords;

 @Schema(description = "Daftar")
        private List<String> questions;

 @Schema(description = " ID")
        @JsonProperty("image_id")
        private String imageId;

 @Schema(description = " (RAGFlow, [[start, end, filename]])")
        private Object positions;
    }

    /**
 * Basis PengetahuanData (VO)
     */
    @Data
    @Builder
    @NoArgsConstructor
    @AllArgsConstructor
 @Schema(description = "Basis PengetahuanData")
    @JsonIgnoreProperties(ignoreUnknown = true)
    public static class MetaSummaryVO implements Serializable {
        private static final long serialVersionUID = 1L;

 @Schema(description = "Dokumen", requiredMode = Schema.RequiredMode.REQUIRED)
        @JsonProperty("total_doc_count")
        private Long totalDocCount;

 @Schema(description = "Token ", requiredMode = Schema.RequiredMode.REQUIRED)
        @JsonProperty("total_token_count")
        private Long totalTokenCount;

 @Schema(description = "BerkasTipe (key: Berkas, value: )")
        @JsonProperty("file_type_distribution")
        private Map<String, Long> fileTypeDistribution;

 @Schema(description = "Status (key: Status, value: )")
        @JsonProperty("status_distribution")
        private Map<String, Long> statusDistribution;

 @Schema(description = "Data (key: , value: /)")
        @JsonProperty("custom_metadata")
        private Map<String, Object> customMetadata;
    }

    /**
 * PerbaruiDataPermintaanParameter
     */
    @Data
    @Builder
    @NoArgsConstructor
    @AllArgsConstructor
 @Schema(description = "PerbaruiDataPermintaanParameter")
    @JsonIgnoreProperties(ignoreUnknown = true)
    public static class MetaBatchReq implements Serializable {
        private static final long serialVersionUID = 1L;

 @Schema(description = ": PerbaruiDokumen (Default)")
        private Selector selector;

 @Schema(description = "TambahPerbaruiDataDaftar")
        private List<UpdateItem> updates;

 @Schema(description = "HapusDataDaftar")
        private List<DeleteItem> deletes;

        /**
 * Dokumen
         */
        @Data
        @Builder
        @NoArgsConstructor
        @AllArgsConstructor
 @Schema(description = "DataPerbarui")
        @JsonIgnoreProperties(ignoreUnknown = true)
        public static class Selector implements Serializable {
            private static final long serialVersionUID = 1L;

 @Schema(description = "Dokumen ID Daftar")
            @JsonProperty("document_ids")
            private List<String> documentIds;

 @Schema(description = "Data (key: , value: )")
            @JsonProperty("metadata_condition")
            private Map<String, Object> metadataCondition;
        }

        /**
 * Perbarui
         */
        @Data
        @Builder
        @NoArgsConstructor
        @AllArgsConstructor
 @Schema(description = "DataPerbarui")
        @JsonIgnoreProperties(ignoreUnknown = true)
        public static class UpdateItem implements Serializable {
            private static final long serialVersionUID = 1L;

 @Schema(description = "Data", requiredMode = Schema.RequiredMode.REQUIRED)
            private String key;

 @Schema(description = "Data", requiredMode = Schema.RequiredMode.REQUIRED)
            private Object value;
        }

        /**
 * Hapus
         */
        @Data
        @Builder
        @NoArgsConstructor
        @AllArgsConstructor
 @Schema(description = "DataHapus")
        @JsonIgnoreProperties(ignoreUnknown = true)
        public static class DeleteItem implements Serializable {
            private static final long serialVersionUID = 1L;

 @Schema(description = "HapusData", requiredMode = Schema.RequiredMode.REQUIRED)
            private String key;
        }
    }

    /**
 * HasilRespons
     */
    @Data
    @Builder
    @NoArgsConstructor
    @AllArgsConstructor
 @Schema(description = "HasilRespons")
    @JsonIgnoreProperties(ignoreUnknown = true)
    public static class ResultVO implements Serializable {
        private static final long serialVersionUID = 1L;

 @Schema(description = "Daftar")
        private List<HitVO> chunks;

 @Schema(description = "Dokumen")
        @JsonProperty("doc_aggs")
        private List<DocAggVO> docAggs;

 @Schema(description = "")
        private Long total;
    }
}
