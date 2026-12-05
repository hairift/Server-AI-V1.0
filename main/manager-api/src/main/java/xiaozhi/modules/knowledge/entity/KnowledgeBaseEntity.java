package xiaozhi.modules.knowledge.entity;

import java.util.Date;

import com.baomidou.mybatisplus.annotation.FieldFill;
import com.baomidou.mybatisplus.annotation.IdType;
import com.baomidou.mybatisplus.annotation.TableField;
import com.baomidou.mybatisplus.annotation.TableId;
import com.baomidou.mybatisplus.annotation.TableName;

import io.swagger.v3.oas.annotations.media.Schema;
import lombok.Data;

@Data
@TableName(value = "ai_rag_dataset", autoResultMap = true)
@Schema(description = "Basis PengetahuanBasis Pengetahuan")
public class KnowledgeBaseEntity {

    @TableId(type = IdType.ASSIGN_UUID)
 @Schema(description = "")
    private String id;

 @Schema(description = "Basis PengetahuanID")
    private String datasetId;

//    @Deprecated
 @Schema(description = "RAGKonfigurasi ModelID (KoneksiRAGFlow)")
    private String ragModelId;

 @Schema(description = "ID")
    private String tenantId;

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

 @Schema(description = "Dokumen")
    private Long documentCount;

 @Schema(description = "Token")
    private Long tokenNum;

 @Schema(description = "Status(0:Nonaktif 1:Aktif)")
    private Integer status;

 @Schema(description = "Buat")
    @TableField(fill = FieldFill.INSERT)
    private Long creator;

 @Schema(description = "BuatWaktu")
    @TableField(fill = FieldFill.INSERT)
    private Date createdAt;

 @Schema(description = "Perbarui")
    @TableField(fill = FieldFill.UPDATE)
    private Long updater;

 @Schema(description = "PerbaruiWaktu")
    @TableField(fill = FieldFill.UPDATE)
    private Date updatedAt;
}