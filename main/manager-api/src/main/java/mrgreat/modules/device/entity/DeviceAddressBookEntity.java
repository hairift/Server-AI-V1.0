package mrgreat.modules.device.entity;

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
@TableName("ai_device_address_book")
@Schema(description = "Perangkat")
public class DeviceAddressBookEntity {

    @TableId(type = IdType.INPUT)
 @Schema(description = "PerangkatMACAlamat")
    private String macAddress;

 @Schema(description = "PerangkatMACAlamat")
    private String targetMac;

 @Schema(description = "")
    private String alias;

 @Schema(description = "Izin")
    private Boolean hasPermission;

    @TableField(fill = FieldFill.INSERT)
 @Schema(description = "Buat")
    private Long creator;

    @TableField(fill = FieldFill.INSERT)
 @Schema(description = "BuatWaktu")
    private Date createDate;

    @TableField(fill = FieldFill.INSERT_UPDATE)
 @Schema(description = "Perbarui")
    private Long updater;

    @TableField(fill = FieldFill.INSERT_UPDATE)
 @Schema(description = "PerbaruiWaktu")
    private Date updateDate;
}