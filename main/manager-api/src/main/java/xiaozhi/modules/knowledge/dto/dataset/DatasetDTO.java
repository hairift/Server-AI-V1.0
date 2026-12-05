package xiaozhi.modules.knowledge.dto.dataset;

import lombok.*;
import io.swagger.v3.oas.annotations.media.Schema;
import java.io.Serializable;
import java.util.List;
import java.util.Map;
import com.fasterxml.jackson.annotation.JsonProperty;
import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import com.fasterxml.jackson.annotation.JsonInclude;
import jakarta.validation.constraints.*;

/**
 * Basis Pengetahuan DTO
 * <p>
 * , Basis PengetahuanPermintaan/Respons. 
 * </p>
 */
@Schema(description = "Basis Pengetahuan DTO")
@JsonIgnoreProperties(ignoreUnknown = true)
public class DatasetDTO {

 // ========== ==========

    /**
 * UraiKonfigurasi
     */
    @Data
    @NoArgsConstructor
    @AllArgsConstructor
    @Builder
 @Schema(description = "UraiKonfigurasi")
    @JsonIgnoreProperties(ignoreUnknown = true)
    public static class ParserConfig implements Serializable {

 @Schema(description = " token ", example = "128")
        @JsonProperty("chunk_token_num")
        private Integer chunkTokenNum;

 @Schema(description = "", example = "\\n!?;. ; !?")
        private String delimiter;

 @Schema(description = ": DeepDOC / Simple", example = "DeepDOC")
        @JsonProperty("layout_recognize")
        private String layoutRecognize;

 @Schema(description = " Excel HTML", example = "false")
        private Boolean html4excel;

 @Schema(description = " (0 Tutup)", example = "0")
        @JsonProperty("auto_keywords")
        private Integer autoKeywords;

 @Schema(description = " (0 Tutup)", example = "0")
        @JsonProperty("auto_questions")
        private Integer autoQuestions;
    }

 // ========== Permintaan ==========

    /**
 * BuatBasis PengetahuanPermintaan ( 1: create)
     */
    @Data
    @NoArgsConstructor
    @AllArgsConstructor
    @Builder
 @Schema(description = "BuatBasis PengetahuanPermintaan")
    @JsonIgnoreProperties(ignoreUnknown = true)
    public static class CreateReq implements Serializable {

 @NotBlank(message = "Basis PengetahuanNamatidak boleh kosong")
 @Schema(description = "Basis PengetahuanNama", requiredMode = Schema.RequiredMode.REQUIRED, example = "my_dataset")
        private String name;

 @Schema(description = "Basis Pengetahuan (Base64 )", example = "")
        private String avatar;

 @Schema(description = "Basis PengetahuanDeskripsi", example = "Dokumen")
        private String description;

 @Schema(description = "Nama", example = "BAAI/bge-large-zh-v1.5")
        @JsonProperty("embedding_model")
        private String embeddingModel;

 @Schema(description = "Izin: me / team", example = "me")
        private String permission;

 @Schema(description = ": naive / manual / qa / table / paper / book / laws / presentation / picture / one / knowledge_graph / email", example = "naive")
        @JsonProperty("chunk_method")
        private String chunkMethod;

 @Schema(description = "UraiKonfigurasi")
        @JsonProperty("parser_config")
        private ParserConfig parserConfig;
    }

    /**
 * PerbaruiBasis PengetahuanPermintaan ( 4: update)
     */
    @Data
    @NoArgsConstructor
    @AllArgsConstructor
    @Builder
 @Schema(description = "PerbaruiBasis PengetahuanPermintaan")
    @JsonIgnoreProperties(ignoreUnknown = true)
    public static class UpdateReq implements Serializable {

 @Schema(description = "Basis PengetahuanNama", example = "updated_dataset")
        private String name;

 @Schema(description = "Basis Pengetahuan (Base64 )", example = "")
        private String avatar;

 @Schema(description = "Basis PengetahuanDeskripsi", example = "PerbaruiDeskripsi")
        private String description;

 @Schema(description = "Izin: me / team", example = "team")
        private String permission;

 @Schema(description = "Nama", example = "BAAI/bge-large-zh-v1.5")
        @JsonProperty("embedding_model")
        private String embeddingModel;

 @Schema(description = ": naive / manual / qa / table / paper / book / laws / presentation / picture / one / knowledge_graph / email", example = "naive")
        @JsonProperty("chunk_method")
        private String chunkMethod;

 @Schema(description = "UraiKonfigurasi")
        @JsonProperty("parser_config")
        private ParserConfig parserConfig;

        @JsonInclude(JsonInclude.Include.NON_NULL)
 @Schema(description = "PageRank (0-100)", example = "50")
        private Integer pagerank;
    }

    /**
 * CariBasis PengetahuanDaftarPermintaan ( 3: list_datasets)
     */
    @Data
    @NoArgsConstructor
    @AllArgsConstructor
    @Builder
 @Schema(description = "CariBasis PengetahuanDaftarPermintaan")
    @JsonIgnoreProperties(ignoreUnknown = true)
    public static class ListReq implements Serializable {

 @Schema(description = " ( 1 )", example = "1")
        private Integer page;

 @Schema(description = "", example = "30")
        @JsonProperty("page_size")
        private Integer pageSize;

 @Schema(description = ": create_time / update_time", example = "create_time")
        private String orderby;

 @Schema(description = "", example = "true")
        private Boolean desc;

 @Schema(description = "Nama ()", example = "my_dataset")
        private String name;

 @Schema(description = "Basis Pengetahuan ID ", example = "abc123")
        private String id;
    }

    /**
 * HapusBasis PengetahuanPermintaan ( 2: delete)
     */
    @Data
    @NoArgsConstructor
    @AllArgsConstructor
    @Builder
 @Schema(description = "HapusBasis PengetahuanPermintaan")
    public static class BatchIdReq implements Serializable {

 @NotNull(message = "Basis Pengetahuan ID Daftartidak boleh kosong")
 @Size(min = 1, message = "Basis Pengetahuan ID")
 @Schema(description = "Basis Pengetahuan ID Daftar", requiredMode = Schema.RequiredMode.REQUIRED, example = "[\"id1\", \"id2\"]")
        private List<String> ids;
    }

    /**
 * GraphRAG Permintaan
     */
    @Data
    @NoArgsConstructor
    @AllArgsConstructor
    @Builder
 @Schema(description = " GraphRAG Permintaan")
    public static class RunGraphRagReq implements Serializable {

 @Schema(description = "TipeDaftar", example = "[\"person\", \"organization\"]")
        @JsonProperty("entity_types")
        private List<String> entityTypes;

 @Schema(description = ": light / fast / full", example = "light")
        private String method;
    }

    /**
 * RAPTOR Permintaan
     */
    @Data
    @NoArgsConstructor
    @AllArgsConstructor
    @Builder
 @Schema(description = " RAPTOR Permintaan")
    public static class RunRaptorReq implements Serializable {

 @Schema(description = "", example = "64")
        @JsonProperty("max_cluster")
        private Integer maxCluster;

 @Schema(description = "", example = "Silakan ...")
        private String prompt;
    }

    /**
 * Tugas ID Respons VO ( 7/8: run_graphrag/run_raptor)
     */
    @Data
    @NoArgsConstructor
    @AllArgsConstructor
    @Builder
 @Schema(description = "Tugas ID Respons")
    @JsonIgnoreProperties(ignoreUnknown = true)
    public static class TaskIdVO implements Serializable {

 @Schema(description = "GraphRAG Tugas ID", example = "task_uuid_12345678")
        @JsonProperty("graphrag_task_id")
        private String graphragTaskId;

 @Schema(description = "RAPTOR Tugas ID", example = "task_uuid_87654321")
        @JsonProperty("raptor_task_id")
        private String raptorTaskId;
    }

 // ========== Respons ==========

    /**
 * Basis PengetahuanDetail VO ( 1/3 Data)
     */
    @Data
    @NoArgsConstructor
    @AllArgsConstructor
    @Builder
 @Schema(description = "Basis PengetahuanDetail VO")
    @JsonIgnoreProperties(ignoreUnknown = true)
    public static class InfoVO implements Serializable {

 @Schema(description = "Basis Pengetahuan ID", example = "abc123")
        private String id;

 @Schema(description = "Basis PengetahuanNama", example = "my_dataset")
        private String name;

 @Schema(description = "Basis Pengetahuan (Base64 )", example = "")
        private String avatar;

 @Schema(description = " ID", example = "tenant_001")
        @JsonProperty("tenant_id")
        private String tenantId;

 @Schema(description = "Basis PengetahuanDeskripsi", example = "Dokumen")
        private String description;

 @Schema(description = "Nama", example = "BAAI/bge-large-zh-v1.5")
        @JsonProperty("embedding_model")
        private String embeddingModel;

 @Schema(description = "Izin: me / team", example = "me")
        private String permission;

 @Schema(description = "", example = "naive")
        @JsonProperty("chunk_method")
        private String chunkMethod;

 @Schema(description = "UraiKonfigurasi")
        @JsonProperty("parser_config")
        private ParserConfig parserConfig;

 @Schema(description = "", example = "1024")
        @JsonProperty("chunk_count")
        private Long chunkCount;

 @Schema(description = "Dokumen", example = "50")
        @JsonProperty("document_count")
        private Long documentCount;

 @Schema(description = "BuatWaktu (Waktu)", example = "1700000000000")
        @JsonProperty("create_time")
        private Long createTime;

 @Schema(description = "PerbaruiWaktu (Waktu)", example = "1700000001000")
        @JsonProperty("update_time")
        private Long updateTime;

 @Schema(description = " Token ", example = "102400")
        @JsonProperty("token_num")
        private Long tokenNum;

 @Schema(description = "Buat (Format: yyyy-MM-dd HH:mm:ss)")
        @JsonProperty("create_date")
        private String createDate;

 @Schema(description = "Perbarui (Format: yyyy-MM-dd HH:mm:ss)")
        @JsonProperty("update_date")
        private String updateDate;
    }

    /**
 * Respons VO
     */
    @Data
    @NoArgsConstructor
    @AllArgsConstructor
    @Builder
 @Schema(description = "Respons VO")
    public static class BatchOperationVO implements Serializable {

 @Schema(description = "Berhasil", example = "5")
        @JsonProperty("success_count")
        private Integer successCount;

 @Schema(description = "KesalahanDaftar")
        private List<Object> errors;
    }

 // ========== ==========

    /**
 * Data VO ( 5: knowledge_graph)
     */
    @Data
    @NoArgsConstructor
    @AllArgsConstructor
    @Builder
 @Schema(description = "Data VO")
    public static class GraphVO implements Serializable {

 @Schema(description = "Daftar")
        private List<Node> nodes;

 @Schema(description = "Daftar")
        private List<Edge> edges;

 @Schema(description = "Data")
        @JsonProperty("mind_map")
        private Map<String, Object> mindMap;

        /**
 * 
         */
        @Data
        @NoArgsConstructor
        @AllArgsConstructor
        @Builder
 @Schema(description = "")
        @JsonIgnoreProperties(ignoreUnknown = true)
        public static class Node implements Serializable {

 @Schema(description = " ID", example = "node_001")
            private String id;

 @Schema(description = "", example = "")
            private String label;

 @Schema(description = "PageRank ", example = "0.85")
            private Double pagerank;

 @Schema(description = "", example = "#FF5733")
            private String color;

 @Schema(description = " URL", example = "https://example.com/icon.png")
            private String img;
        }

        /**
 * 
         */
        @Data
        @NoArgsConstructor
        @AllArgsConstructor
        @Builder
 @Schema(description = "")
        @JsonIgnoreProperties(ignoreUnknown = true)
        public static class Edge implements Serializable {

 @Schema(description = " ID", example = "node_001")
            private String source;

 @Schema(description = " ID", example = "node_002")
            private String target;

 @Schema(description = "", example = "0.75")
            private Double weight;

 @Schema(description = " (Deskripsi)", example = "")
            private String label;
        }
    }

 // ========== Tugas (GraphRAG/RAPTOR) ==========

    /**
 * Tugas VO ( 9/10: Tugas)
     */
    @Data
    @NoArgsConstructor
    @AllArgsConstructor
    @Builder
 @Schema(description = "Tugas VO")
    @JsonIgnoreProperties(ignoreUnknown = true)
    public static class TaskTraceVO implements Serializable {

 @Schema(description = "Tugas ID", example = "task_001")
        private String id;

 @Schema(description = "Dokumen ID", example = "doc_001")
        @JsonProperty("doc_id")
        private String docId;

 @Schema(description = "", example = "1")
        @JsonProperty("from_page")
        private Integer fromPage;

 @Schema(description = "", example = "10")
        @JsonProperty("to_page")
        private Integer toPage;

 @Schema(description = " (0.0 - 1.0)", example = "0.75")
        private Double progress;

 @Schema(description = "Pesan", example = "sedang Proses 5 ...")
        @JsonProperty("progress_msg")
        private String progressMsg;

 @Schema(description = "BuatWaktu (Waktu)", example = "1700000000000")
        @JsonProperty("create_time")
        private Long createTime;

 @Schema(description = "PerbaruiWaktu (Waktu)", example = "1700000001000")
        @JsonProperty("update_time")
        private Long updateTime;
    }
}
