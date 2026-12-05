package mrgreat.modules.agent.controller;

import java.util.List;
import java.util.Map;

import org.apache.shiro.authz.annotation.RequiresPermissions;
import org.springframework.web.bind.annotation.DeleteMapping;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.PutMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

import com.baomidou.mybatisplus.core.conditions.query.QueryWrapper;
import com.baomidou.mybatisplus.core.metadata.IPage;
import com.baomidou.mybatisplus.extension.plugins.pagination.Page;

import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.Parameter;
import io.swagger.v3.oas.annotations.Parameters;
import io.swagger.v3.oas.annotations.tags.Tag;
import jakarta.validation.Valid;
import lombok.AllArgsConstructor;
import mrgreat.common.constant.Constant;
import mrgreat.common.page.PageData;
import mrgreat.common.utils.ConvertUtils;
import mrgreat.common.utils.Result;
import mrgreat.common.utils.ResultUtils;
import mrgreat.modules.agent.entity.AgentTemplateEntity;
import mrgreat.modules.agent.service.AgentTemplateService;
import mrgreat.modules.agent.vo.AgentTemplateVO;

@Tag(name = "Agen AITemplate")
@AllArgsConstructor
@RestController
@RequestMapping("/agent/template")
public class AgentTemplateController {
    
    private final AgentTemplateService agentTemplateService;
    
 // normal Izin( superAdmin): 
 // PenggunaCariTemplate, /page , . 
    @GetMapping
 @Operation(summary = "Agen AITemplateDaftar")
    @RequiresPermissions("sys:role:normal")
    public Result<List<AgentTemplateEntity>> getAgentTemplates() {
        List<AgentTemplateEntity> list = agentTemplateService
                .list(new QueryWrapper<AgentTemplateEntity>().orderByAsc("sort"));
        return new Result<List<AgentTemplateEntity>>().ok(list);
    }

    @GetMapping("/page")
 @Operation(summary = "AmbilTemplateDaftar")
    @RequiresPermissions("sys:role:superAdmin")
    @Parameters({
 @Parameter(name = Constant.PAGE, description = ", 1", required = true),
 @Parameter(name = Constant.LIMIT, description = "", required = true),
 @Parameter(name = "agentName", description = "TemplateNama, Cari")
    })
    public Result<PageData<AgentTemplateVO>> getAgentTemplatesPage(
            @Parameter(hidden = true) @RequestParam Map<String, Object> params) {
        
 // Buat
        int page = Integer.parseInt(params.getOrDefault(Constant.PAGE, "1").toString());
        int limit = Integer.parseInt(params.getOrDefault(Constant.LIMIT, "10").toString());
        Page<AgentTemplateEntity> pageInfo = new Page<>(page, limit);
        
 // BuatCari
        QueryWrapper<AgentTemplateEntity> wrapper = new QueryWrapper<>();
        String agentName = (String) params.get("agentName");
        if (agentName != null && !agentName.isEmpty()) {
            wrapper.like("agent_name", agentName);
        }
        wrapper.orderByAsc("sort");
        
 // Cari
        IPage<AgentTemplateEntity> pageResult = agentTemplateService.page(pageInfo, wrapper);
        
 // ConvertUtilsVODaftar
        List<AgentTemplateVO> voList = ConvertUtils.sourceToTarget(pageResult.getRecords(), AgentTemplateVO.class);

 // : BuatPageData, +setter
        PageData<AgentTemplateVO> pageData = new PageData<>(voList, pageResult.getTotal());

        return new Result<PageData<AgentTemplateVO>>().ok(pageData);
    }
    
    @GetMapping("/{id}")
 @Operation(summary = "AmbilTemplateDetail")
    @RequiresPermissions("sys:role:superAdmin")
    public Result<AgentTemplateVO> getAgentTemplateById(@PathVariable("id") String id) {
        AgentTemplateEntity template = agentTemplateService.getById(id);
        if (template == null) {
 return ResultUtils.error("Templatetidak ditemukan");
        }
        
 // ConvertUtilsVO
        AgentTemplateVO vo = ConvertUtils.sourceToTarget(template, AgentTemplateVO.class);
        
        return ResultUtils.success(vo);
    }
    
    @PostMapping
 @Operation(summary = "BuatTemplate")
    @RequiresPermissions("sys:role:superAdmin")
    public Result<AgentTemplateEntity> createAgentTemplate(@Valid @RequestBody AgentTemplateEntity template) {
 // 
        template.setSort(agentTemplateService.getNextAvailableSort());
        
        boolean saved = agentTemplateService.save(template);
        if (saved) {
            return ResultUtils.success(template);
        } else {
 return ResultUtils.error("BuatTemplateGagal");
        }
    }
    
    @PutMapping
 @Operation(summary = "PerbaruiTemplate")
    @RequiresPermissions("sys:role:superAdmin")
    public Result<AgentTemplateEntity> updateAgentTemplate(@Valid @RequestBody AgentTemplateEntity template) {
        boolean updated = agentTemplateService.updateById(template);
        if (updated) {
            return ResultUtils.success(template);
        } else {
 return ResultUtils.error("PerbaruiTemplateGagal");
        }
    }
    
    @DeleteMapping("/{id}")
 @Operation(summary = "HapusTemplate")
    @RequiresPermissions("sys:role:superAdmin")
    public Result<String> deleteAgentTemplate(@PathVariable("id") String id) {
 // CariHapusTemplate, Ambil
        AgentTemplateEntity template = agentTemplateService.getById(id);
        if (template == null) {
 return ResultUtils.error("Templatetidak ditemukan");
        }
        
        Integer deletedSort = template.getSort();
        
 // Hapus
        boolean deleted = agentTemplateService.removeById(id);
        if (deleted) {
 // HapusBerhasil, Template
            agentTemplateService.reorderTemplatesAfterDelete(deletedSort);
 return ResultUtils.success("HapusTemplateBerhasil");
        } else {
 return ResultUtils.error("HapusTemplateGagal");
        }
    }
    
    
 // Hapus, URL
    @PostMapping("/batch-remove")
 @Operation(summary = "HapusTemplate")
    @RequiresPermissions("sys:role:superAdmin")
    public Result<String> batchRemoveAgentTemplates(@RequestBody List<String> ids) {
        boolean deleted = agentTemplateService.removeByIds(ids);
        if (deleted) {
 return ResultUtils.success("HapusBerhasil");
        } else {
 return ResultUtils.error("HapusTemplateGagal");
        }
    }
}