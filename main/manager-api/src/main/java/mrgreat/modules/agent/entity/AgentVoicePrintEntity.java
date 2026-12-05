package mrgreat.modules.agent.entity;

import java.util.Date;

import com.baomidou.mybatisplus.annotation.FieldFill;
import com.baomidou.mybatisplus.annotation.IdType;
import com.baomidou.mybatisplus.annotation.TableField;
import com.baomidou.mybatisplus.annotation.TableId;
import com.baomidou.mybatisplus.annotation.TableName;

import lombok.Data;

/**
 * Agen AI
 *
 * @author zjy
 */
@TableName(value = "ai_agent_voice_print")
@Data
public class AgentVoicePrintEntity {
    /**
 * id
     */
    @TableId(type = IdType.ASSIGN_UUID)
    private String id;
    /**
 * Agen AIid
     */
    private String agentId;
    /**
 * Audioid
     */
    private String audioId;
    /**
 * 
     */
    private String sourceName;
    /**
 * Deskripsi
     */
    private String introduce;

    /**
 * Buat
     */
    @TableField(fill = FieldFill.INSERT)
    private Long creator;
    /**
 * BuatWaktu
     */
    @TableField(fill = FieldFill.INSERT)
    private Date createDate;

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
