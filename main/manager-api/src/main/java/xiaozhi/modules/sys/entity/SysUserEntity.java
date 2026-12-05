package xiaozhi.modules.sys.entity;

import java.util.Date;

import com.baomidou.mybatisplus.annotation.FieldFill;
import com.baomidou.mybatisplus.annotation.TableField;
import com.baomidou.mybatisplus.annotation.TableName;

import lombok.Data;
import lombok.EqualsAndHashCode;
import xiaozhi.common.entity.BaseEntity;

/**
 * Pengguna
 */
@Data
@EqualsAndHashCode(callSuper = false)
@TableName("sys_user")
public class SysUserEntity extends BaseEntity {
    /**
 * Pengguna
     */
    private String username;
    /**
 * Kata Sandi
     */
    private String password;
    /**
 * 0: 1: 
     */
    private Integer superAdmin;
    /**
 * Status 0: 1: 
     */
    private Integer status;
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