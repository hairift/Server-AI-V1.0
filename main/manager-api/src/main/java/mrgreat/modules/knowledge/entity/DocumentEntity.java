package mrgreat.modules.knowledge.entity;

import java.io.Serializable;
import java.util.Date;

import com.baomidou.mybatisplus.annotation.FieldFill;
import com.baomidou.mybatisplus.annotation.IdType;
import com.baomidou.mybatisplus.annotation.TableField;
import com.baomidou.mybatisplus.annotation.TableId;
import com.baomidou.mybatisplus.annotation.TableName;

import io.swagger.v3.oas.annotations.media.Schema;
import lombok.Data;

/**
 * Dokumen (Shadow DB for RAGFlow Documents)
 * : ai_knowledge_document
 */
@Data
@TableName(value = "ai_rag_knowledge_document", autoResultMap = true)
@Schema(description = "Basis PengetahuanDokumen")
public class DocumentEntity implements Serializable {
    private static final long serialVersionUID = 1L;

    @TableId(type = IdType.ASSIGN_UUID)
 @Schema(description = "ID")
    private String id;

 @Schema(description = "Basis PengetahuanID ( ai_rag_dataset.dataset_id)")
    private String datasetId;

 @Schema(description = "RAGFlowDokumenID (ID)")
    private String documentId;

 @Schema(description = "DokumenNama")
    private String name;

 @Schema(description = "Berkas(Bytes)")
    private Long size;

 @Schema(description = "BerkasTipe(pdf/doc/txt)")
    private String type;

 @Schema(description = "")
    private String chunkMethod;

 @Schema(description = "UraiKonfigurasi(JSON String)")
    private String parserConfig;

 @Schema(description = "Status (1: Aktif/, 0: Nonaktif/)")
    private String status;

 @Schema(description = "Status (UNSTART/RUNNING/CANCEL/DONE/FAIL)")
    private String run;

 @Schema(description = "Urai (0.0 ~ 1.0)")
    private Double progress;

 @Schema(description = " (Base64 URL)")
    private String thumbnail;

 @Schema(description = "UraiDurasi (: )")
    private Double processDuration;

 @Schema(description = "Data (JSON Format)")
    private String metaFields;

 @Schema(description = "Tipe (local, s3, url )")
    private String sourceType;

 @Schema(description = "UraiKesalahan")
    private String error;

 @Schema(description = "")
    private Integer chunkCount;

 @Schema(description = "Token")
    private Long tokenCount;

 @Schema(description = "Aktif (0:Nonaktif 1:Aktif)")
    private Integer enabled;

 @Schema(description = "Buat")
    @TableField(fill = FieldFill.INSERT)
    private Long creator;

 @Schema(description = "BuatWaktu")
    @TableField(fill = FieldFill.INSERT)
    private Date createdAt;

 @Schema(description = "PerbaruiWaktu")
    @TableField(fill = FieldFill.UPDATE)
    private Date updatedAt;

 @Schema(description = "Waktu")
    private Date lastSyncAt;
}
