package mrgreat.modules.sys.entity;

import java.util.Date;

import com.baomidou.mybatisplus.annotation.FieldFill;
import com.baomidou.mybatisplus.annotation.TableField;
import com.baomidou.mybatisplus.annotation.TableName;

import lombok.Data;
import lombok.EqualsAndHashCode;
import mrgreat.common.entity.BaseEntity;

/**
 * KamusTipe
 */
@Data
@EqualsAndHashCode(callSuper = false)
@TableName("sys_dict_type")
public class SysDictTypeEntity extends BaseEntity {
    /**
 * KamusTipe
     */
    private String dictType;
    /**
 * KamusNama
     */
    private String dictName;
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