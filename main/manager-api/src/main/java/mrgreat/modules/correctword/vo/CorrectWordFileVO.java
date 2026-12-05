package mrgreat.modules.correctword.vo;

import java.util.Date;
import java.util.List;

import io.swagger.v3.oas.annotations.media.Schema;
import lombok.Data;

@Data
@Schema(description = "BerkasDaftarVO")
public class CorrectWordFileVO {

 @Schema(description = "BerkasID")
    private String id;

 @Schema(description = "Berkas")
    private String fileName;

 @Schema(description = "")
    private Integer wordCount;

 @Schema(description = ", ")
    private List<String> content;

 @Schema(description = "BuatWaktu")
    private Date createdAt;

 @Schema(description = "PerbaruiWaktu")
    private Date updatedAt;
}
