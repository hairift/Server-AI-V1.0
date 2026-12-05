package xiaozhi.modules.device.entity;

import java.util.Date;

import com.baomidou.mybatisplus.annotation.FieldFill;
import com.baomidou.mybatisplus.annotation.IdType;
import com.baomidou.mybatisplus.annotation.TableField;
import com.baomidou.mybatisplus.annotation.TableId;
import com.baomidou.mybatisplus.annotation.TableName;

import io.swagger.v3.oas.annotations.media.Schema;
import lombok.Data;
import lombok.EqualsAndHashCode;

@Data
@EqualsAndHashCode(callSuper = false)
@TableName("ai_device")
@Schema(description = "Perangkat")
public class DeviceEntity {

    @TableId(type = IdType.ASSIGN_UUID)
    @Schema(description = "ID")
    private String id;

 @Schema(description = "PenggunaID")
    private Long userId;

 @Schema(description = "MACAlamat")
    private String macAddress;

 @Schema(description = "KoneksiWaktu")
    private Date lastConnectedAt;

 @Schema(description = "Perbarui(0Tutup/1Aktifkan)")
    private Integer autoUpdate;

 @Schema(description = "Perangkat")
    private String board;

 @Schema(description = "Perangkat")
    private String alias;

 @Schema(description = "Agen AIID")
    private String agentId;

 @Schema(description = "")
    private String appVersion;

 @Schema(description = "")
    private Integer sort;

 @Schema(description = "Perbarui")
    @TableField(fill = FieldFill.UPDATE)
    private Long updater;

 @Schema(description = "PerbaruiWaktu")
    @TableField(fill = FieldFill.UPDATE)
    private Date updateDate;

 @Schema(description = "Buat")
    @TableField(fill = FieldFill.INSERT)
    private Long creator;

 @Schema(description = "BuatWaktu")
    @TableField(fill = FieldFill.INSERT)
    private Date createDate;
}