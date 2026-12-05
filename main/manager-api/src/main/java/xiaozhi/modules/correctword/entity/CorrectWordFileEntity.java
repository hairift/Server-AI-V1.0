package xiaozhi.modules.correctword.entity;

import java.util.Date;

import com.baomidou.mybatisplus.annotation.IdType;
import com.baomidou.mybatisplus.annotation.TableId;
import com.baomidou.mybatisplus.annotation.TableName;

import io.swagger.v3.oas.annotations.media.Schema;
import lombok.Data;

@Data
@TableName("ai_agent_correct_word_file")
@Schema(description = "Agen AIBerkas")
public class CorrectWordFileEntity {

    @TableId(type = IdType.ASSIGN_UUID)
 @Schema(description = "BerkasID")
    private String id;

 @Schema(description = "Berkas")
    private String fileName;

 @Schema(description = "")
    private Integer wordCount;

 @Schema(description = "Berkas(Unduh)")
    private String content;

 @Schema(description = "Buat")
    private Long creator;

 @Schema(description = "BuatWaktu")
    private Date createdAt;

 @Schema(description = "Perbarui")
    private Long updater;

 @Schema(description = "PerbaruiWaktu")
    private Date updatedAt;
}
