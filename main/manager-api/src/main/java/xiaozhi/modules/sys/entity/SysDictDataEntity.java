package xiaozhi.modules.sys.entity;

import java.util.Date;

import com.baomidou.mybatisplus.annotation.FieldFill;
import com.baomidou.mybatisplus.annotation.TableField;
import com.baomidou.mybatisplus.annotation.TableName;

import lombok.Data;
import lombok.EqualsAndHashCode;
import xiaozhi.common.entity.BaseEntity;

/**
 * DataKamus
 */
@Data
@EqualsAndHashCode(callSuper = false)
@TableName("sys_dict_data")
public class SysDictDataEntity extends BaseEntity {
    /**
 * KamusTipeID
     */
    private Long dictTypeId;
    /**
 * Kamus
     */
    private String dictLabel;
    /**
 * Kamus
     */
    private String dictValue;
    /**
 * Catatan
     */
    private String remark;
    /**
 * 
     */
    private Integer sort;
    /**
 * Perbarui
     */
    @TableField(fill = FieldFill.INSERT_UPDATE)
    private Long updater;
    /**
 * PerbaruiWaktu
     */
    @TableField(fill = FieldFill.INSERT_UPDATE)
    private Date updateDate;
}