package mrgreat.modules.sys.entity;

import java.util.Date;

import com.baomidou.mybatisplus.annotation.FieldFill;
import com.baomidou.mybatisplus.annotation.TableField;
import com.baomidou.mybatisplus.annotation.TableName;

import lombok.Data;
import lombok.EqualsAndHashCode;
import mrgreat.common.entity.BaseEntity;

/**
 * Parameter
 */
@Data
@EqualsAndHashCode(callSuper = false)
@TableName("sys_params")
public class SysParamsEntity extends BaseEntity {
    /**
 * Parameter
     */
    private String paramCode;
    /**
 * Parameter
     */
    private String paramValue;
    /**
 * Tipe: string-, number-, boolean-, array-
     */
    private String valueType;
    /**
 * Tipe 0: Parameter 1: Parameter
     */
    private Integer paramType;
    /**
 * Catatan
     */
    private String remark;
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