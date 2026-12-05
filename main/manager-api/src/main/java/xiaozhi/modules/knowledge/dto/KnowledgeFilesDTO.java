package xiaozhi.modules.knowledge.dto;

import java.io.Serial;
import java.io.Serializable;
import java.util.Date;
import java.util.Map;

import io.swagger.v3.oas.annotations.media.Schema;
import com.fasterxml.jackson.annotation.JsonIgnoreProperties;
import lombok.Data;

@Data
@Schema(description = "Basis PengetahuanDokumen")
@JsonIgnoreProperties(ignoreUnknown = true)
public class KnowledgeFilesDTO implements Serializable {

    @Serial
    private static final long serialVersionUID = 1L;
 @Schema(description = "")
    private String id;

 @Schema(description = "DokumenID")
    private String documentId;

 @Schema(description = "Basis PengetahuanID")
    private String datasetId;

 @Schema(description = "DokumenNama")
    private String name;

 @Schema(description = "DokumenTipe")
    private String fileType;

 @Schema(description = "Berkas()")
    private Long fileSize;

 @Schema(description = "BerkasPath")
    private String filePath;

 @Schema(description = "Urai (0.0 ~ 1.0)")
    private Double progress;

 @Schema(description = " (Base64 URL)")
    private String thumbnail;

 @Schema(description = "UraiDurasi (: )")
    private Double processDuration;

 @Schema(description = "Tipe (local, s3, url )")
    private String sourceType;

 @Schema(description = "Data (Map Format)")
    private Map<String, Object> metaFields;

 @Schema(description = "")
    private String chunkMethod;

 @Schema(description = "UraiKonfigurasi")
    private Map<String, Object> parserConfig;

 @Schema(description = "Status (1: Aktif/, 0: Nonaktif/)")
    private String status;

 @Schema(description = "Status (UNSTART/RUNNING/CANCEL/DONE/FAIL)")
    private String run;

 @Schema(description = "Buat")
    private Long creator;

 @Schema(description = "BuatWaktu")
    private Date createdAt;

 @Schema(description = "Perbarui")
    private Long updater;

 @Schema(description = "PerbaruiWaktu")
    private Date updatedAt;

 @Schema(description = "")
    private Integer chunkCount;

 @Schema(description = "Token")
    private Long tokenCount;

 @Schema(description = "UraiKesalahan")
    private String error;

 // DokumenUraiStatus
    private static final Integer STATUS_UNSTART = 0;
    private static final Integer STATUS_RUNNING = 1;
    private static final Integer STATUS_CANCEL = 2;
    private static final Integer STATUS_DONE = 3;
    private static final Integer STATUS_FAIL = 4;

    /**
 * AmbilDokumenUraiStatus(run)
     */
    public Integer getParseStatusCode() {
        if (run == null) {
            return STATUS_UNSTART;
        }

 // RAGFlowrunStatus
        switch (run.toUpperCase()) {
            case "RUNNING":
                return STATUS_RUNNING;
            case "CANCEL":
                return STATUS_CANCEL;
            case "DONE":
                return STATUS_DONE;
            case "FAIL":
                return STATUS_FAIL;
            case "UNSTART":
            default:
                return STATUS_UNSTART;
        }
    }

}