package xiaozhi.modules.knowledge.dto.document;

import lombok.*;
import io.swagger.v3.oas.annotations.media.Schema;
import java.io.Serializable;
import java.util.List;
import java.util.Map;
import com.fasterxml.jackson.annotation.JsonProperty;
import com.fasterxml.jackson.annotation.JsonAlias;
import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import jakarta.validation.constraints.*;

/**
 * Dokumen DTO
 */
@Schema(description = "Dokumen DTO")
@JsonIgnoreProperties(ignoreUnknown = true)
public class DocumentDTO {

    /**
 * UnggahDokumenPermintaanParameter
     */
    @Data
    @Builder
    @NoArgsConstructor
    @AllArgsConstructor
 @Schema(description = "UnggahDokumenPermintaanParameter")
    @JsonIgnoreProperties(ignoreUnknown = true)
    public static class UploadReq implements Serializable {
        private static final long serialVersionUID = 1L;

 @Schema(description = "Basis Pengetahuan ID ()", requiredMode = Schema.RequiredMode.REQUIRED)
        @JsonProperty("dataset_id")
 @NotBlank(message = "Basis PengetahuanIDtidak boleh kosong")
        private String datasetId;

 @Schema(description = "Berkas (, Berkas)")
        private String name;

 @Schema(description = "")
        @JsonProperty("chunk_method")
        private DocumentDTO.InfoVO.ChunkMethod chunkMethod;

 @Schema(description = "UraiParameterKonfigurasi")
        @JsonProperty("parser_config")
        private DocumentDTO.InfoVO.ParserConfig parserConfig;

 @Schema(description = "BerkasPath (Default /)")
        @JsonProperty("parent_path")
        private String parentPath;

 @Schema(description = "Data")
        @JsonProperty("meta")
        private Map<String, Object> metaFields;

 @Schema(description = "Berkas ( PDF, DOCX, TXT, MD Format)", requiredMode = Schema.RequiredMode.REQUIRED)
 @NotNull(message = "UnggahBerkastidak boleh kosong")
        private org.springframework.web.multipart.MultipartFile file;
    }

    /**
 * PerbaruiDokumenPermintaanParameter
     */
    @Data
    @Builder
    @NoArgsConstructor
    @AllArgsConstructor
 @Schema(description = "PerbaruiDokumenPermintaanParameter")
    @JsonIgnoreProperties(ignoreUnknown = true)
    public static class UpdateReq implements Serializable {
        private static final long serialVersionUID = 1L;

 @Schema(description = "DokumenNama (Berkas, Tipe)")
        private String name;

 @Schema(description = "Aktif/NonaktifStatus (true: Aktif, false: Nonaktif; Nonaktif)")
        private Boolean enabled;

 @Schema(description = "Urai (UbahUraiStatus)")
        @JsonProperty("chunk_method")
        private InfoVO.ChunkMethod chunkMethod;

 @Schema(description = "UraiKonfigurasi ( chunk_method )")
        @JsonProperty("parser_config")
        private InfoVO.ParserConfig parserConfig;
    }

    /**
 * AmbilDokumenDaftarPermintaanParameter
     */
    @Data
    @Builder
    @NoArgsConstructor
    @AllArgsConstructor
 @Schema(description = "AmbilDokumenDaftarPermintaanParameter")
    @JsonIgnoreProperties(ignoreUnknown = true)
    public static class ListReq implements Serializable {
        private static final long serialVersionUID = 1L;

 @Schema(description = " (Default: 1)")
        private Integer page;

 @Schema(description = " (Default: 30)")
        @JsonProperty("page_size")
        private Integer pageSize;

 @Schema(description = " (: create_time, name, size; Default: create_time)")
        private String orderby;

 @Schema(description = " (true: /; false: /; Default: true)")
        private Boolean desc;

 @Schema(description = ": Dokumen ID")
        private String id;

 @Schema(description = ": DokumenNama ()")
        private String name;

 @Schema(description = ": DokumenNama")
        private String keywords;

 @Schema(description = ": BerkasDaftar ( ['pdf', 'docx'])")
        private List<String> suffix;

 @Schema(description = ": StatusDaftar")
        private List<InfoVO.RunStatus> run;

 @Schema(description = ": BuatWaktu (Waktu, )")
        @JsonProperty("create_time_from")
        private Long createTimeFrom;

 @Schema(description = ": BuatWaktu (Waktu, )")
        @JsonProperty("create_time_to")
        private Long createTimeTo;
    }

    /**
 * DokumenPermintaanParameter (Hapus, Urai)
     */
    @Data
    @Builder
    @NoArgsConstructor
    @AllArgsConstructor
 @Schema(description = "DokumenPermintaanParameter")
    @JsonIgnoreProperties(ignoreUnknown = true)
    public static class BatchIdReq implements Serializable {
        private static final long serialVersionUID = 1L;

 @Schema(description = "Dokumen ID Daftar", requiredMode = Schema.RequiredMode.REQUIRED)
 @JsonProperty("ids") // , document_ids, ids
        @JsonAlias("document_ids")
 @NotEmpty(message = "DokumenIDDaftartidak boleh kosong")
        private List<String> ids;
    }

    /**
 * Basis PengetahuanDokumen VO
     */
    @Data
    @Builder
    @NoArgsConstructor
    @AllArgsConstructor
 @Schema(description = "Basis PengetahuanDokumen")
    @JsonIgnoreProperties(ignoreUnknown = true)
    public static class InfoVO implements Serializable {
        private static final long serialVersionUID = 1L;

 @Schema(description = "Dokumen ID ()", requiredMode = Schema.RequiredMode.REQUIRED)
        private String id;

 @Schema(description = "Dokumen URL (Base64 )")
        private String thumbnail;

 @Schema(description = "Basis Pengetahuan ID", requiredMode = Schema.RequiredMode.REQUIRED)
        @JsonProperty("dataset_id")
        private String datasetId;

 @Schema(description = "DokumenUrai (Dokumen)")
        @JsonProperty("chunk_method")
        private ChunkMethod chunkMethod;

 @Schema(description = " ETL Pipeline ID ()")
        @JsonProperty("pipeline_id")
        private String pipelineId;

 @Schema(description = "DokumenUraiKonfigurasi")
        @JsonProperty("parser_config")
        private ParserConfig parserConfig;

 @Schema(description = "Tipe ( local, s3, url )")
        @JsonProperty("source_type")
        private String sourceType;

 @Schema(description = "DokumenBerkasTipe ( pdf, docx, txt)", requiredMode = Schema.RequiredMode.REQUIRED)
        private String type;

 @Schema(description = "BuatPengguna ID")
        @JsonProperty("created_by")
        private String createdBy;

 @Schema(description = "DokumenNama ()", requiredMode = Schema.RequiredMode.REQUIRED)
        private String name;

 @Schema(description = "BerkasPath")
        private String location;

 @Schema(description = "Berkas (: Bytes)")
        private Long size;

 @Schema(description = " Token (Urai)")
        @JsonProperty("token_count")
        private Long tokenCount;

 @Schema(description = " (Chunk) ")
        @JsonProperty("chunk_count")
        private Long chunkCount;

 @Schema(description = "Urai (0.0 ~ 1.0, 1.0 )")
        private Double progress;

 @Schema(description = "DeskripsiKesalahan")
        @JsonProperty("progress_msg")
        private String progressMsg;

 @Schema(description = "ProsesWaktu (RAGFlowRFC1123Format)")
        @JsonProperty("process_begin_at")
        private String processBeginAt;

 @Schema(description = "ProsesDurasi (: )")
        @JsonProperty("process_duration")
        private Double processDuration;

 @Schema(description = "Data (Key-Value )")
        @JsonProperty("meta_fields")
        private Map<String, Object> metaFields;

 @Schema(description = "Berkas ()")
        private String suffix;

 @Schema(description = "DokumenUraiStatus")
        private RunStatus run;

 @Schema(description = "DokumenStatus (1: Aktif/, 0: Nonaktif/)", requiredMode = Schema.RequiredMode.REQUIRED)
        private String status;

 @Schema(description = "BuatWaktu (Waktu, )", requiredMode = Schema.RequiredMode.REQUIRED)
        @JsonProperty("create_time")
        private Long createTime;

 @Schema(description = "Buat (RAGFlowRFC1123Format)")
        @JsonProperty("create_date")
        private String createDate;

 @Schema(description = "PerbaruiWaktu (Waktu, )")
        @JsonProperty("update_time")
        private Long updateTime;

 @Schema(description = "Perbarui (RAGFlowRFC1123Format)")
        @JsonProperty("update_date")
        private String updateDate;

        /**
 * Urai (ChunkMethod)
         */
        public enum ChunkMethod {
 @Schema(description = ": TeksDokumen")
            @JsonProperty("naive")
            NAIVE,
 @Schema(description = ": Pengguna")
            @JsonProperty("manual")
            MANUAL,
 @Schema(description = ": Q&A FormatDokumen")
            @JsonProperty("qa")
            QA,
 @Schema(description = ": Excel CSV Data")
            @JsonProperty("table")
            TABLE,
 @Schema(description = ": ")
            @JsonProperty("paper")
            PAPER,
 @Schema(description = ": ")
            @JsonProperty("book")
            BOOK,
 @Schema(description = ": ")
            @JsonProperty("laws")
            LAWS,
 @Schema(description = ": PPT Berkas")
            @JsonProperty("presentation")
            PRESENTATION,
 @Schema(description = ": OCR Deskripsi")
            @JsonProperty("picture")
            PICTURE,
 @Schema(description = ": Dokumen")
            @JsonProperty("one")
            ONE,
 @Schema(description = ": ")
            @JsonProperty("knowledge_graph")
            KNOWLEDGE_GRAPH,
 @Schema(description = ": Format")
            @JsonProperty("email")
            EMAIL;
        }

        /**
 * Status (RunStatus)
         */
        public enum RunStatus {
 @Schema(description = ": UraiAntrean")
            @JsonProperty("UNSTART")
            UNSTART,
 @Schema(description = ": sedang Urai")
            @JsonProperty("RUNNING")
            RUNNING,
 @Schema(description = ": Pengguna")
            @JsonProperty("CANCEL")
            CANCEL,
 @Schema(description = "selesai: UraiBerhasil")
            @JsonProperty("DONE")
            DONE,
 @Schema(description = "Gagal: Urai")
            @JsonProperty("FAIL")
            FAIL;
        }

        /**
 * 
         */
        public enum LayoutRecognize {
 @Schema(description = "Dokumen: ")
            @JsonProperty("DeepDOC")
            DeepDOC,
 @Schema(description = ": Teks")
            @JsonProperty("Simple")
            Simple;
        }

        @Data
        @Builder
        @NoArgsConstructor
        @AllArgsConstructor
 @Schema(description = "DokumenUraiParameterKonfigurasi")
        @JsonIgnoreProperties(ignoreUnknown = true)
        public static class ParserConfig implements Serializable {
            private static final long serialVersionUID = 1L;

 @Schema(description = " Token (: 512, 1024, 2048)")
            @JsonProperty("chunk_token_num")
            private Integer chunkTokenNum;

 @Schema(description = " (, \\n)")
            private String delimiter;

 @Schema(description = " (DeepDOC/Simple)")
            @JsonProperty("layout_recognize")
            private LayoutRecognize layoutRecognize;

 @Schema(description = " Excel HTML ")
            @JsonProperty("html4excel")
            private Boolean html4excel;

 @Schema(description = " (0 )")
            @JsonProperty("auto_keywords")
            private Integer autoKeywords;

 @Schema(description = " (0 )")
            @JsonProperty("auto_questions")
            private Integer autoQuestions;

 @Schema(description = "")
            @JsonProperty("topn_tags")
            private Integer topnTags;

 @Schema(description = "RAPTOR Konfigurasi")
            private RaptorConfig raptor;

 @Schema(description = "GraphRAG Konfigurasi")
            @JsonProperty("graphrag")
            private GraphRagConfig graphRag;

            @Data
            @Builder
            @NoArgsConstructor
            @AllArgsConstructor
 @Schema(description = "RAPTOR () Konfigurasi")
            @JsonIgnoreProperties(ignoreUnknown = true)
            public static class RaptorConfig implements Serializable {
                private static final long serialVersionUID = 1L;
 @Schema(description = "Aktif RAPTOR ")
                @JsonProperty("use_raptor")
                private Boolean useRaptor;
            }

            @Data
            @Builder
            @NoArgsConstructor
            @AllArgsConstructor
 @Schema(description = "GraphRAG () Konfigurasi")
            @JsonIgnoreProperties(ignoreUnknown = true)
            public static class GraphRagConfig implements Serializable {
                private static final long serialVersionUID = 1L;
 @Schema(description = "Aktif GraphRAG ")
                @JsonProperty("use_graphrag")
                private Boolean useGraphRag;
            }
        }
    }
}
