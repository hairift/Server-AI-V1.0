package mrgreat.modules.security.entity;

import java.io.Serializable;
import java.util.Date;

import com.baomidou.mybatisplus.annotation.FieldFill;
import com.baomidou.mybatisplus.annotation.TableField;
import com.baomidou.mybatisplus.annotation.TableId;
import com.baomidou.mybatisplus.annotation.TableName;

import lombok.Data;

/**
 * PenggunaToken
 */
@Data
@TableName("sys_user_token")
public class SysUserTokenEntity implements Serializable {

    /**
     * id
     */
    @TableId
    private Long id;
    /**
 * PenggunaID
     */
    private Long userId;
    /**
 * Penggunatoken
     */
    private String token;
    /**
 * Waktu
     */
    private Date expireDate;
    /**
 * PerbaruiWaktu
     */
    private Date updateDate;
    /**
 * BuatWaktu
     */
    @TableField(fill = FieldFill.INSERT)
    private Date createDate;

}