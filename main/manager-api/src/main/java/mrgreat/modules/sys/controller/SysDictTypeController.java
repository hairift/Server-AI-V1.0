package mrgreat.modules.sys.controller;

import java.util.Map;

import org.apache.shiro.authz.annotation.RequiresPermissions;
import org.springframework.web.bind.annotation.GetMapping;
import org.springframework.web.bind.annotation.PathVariable;
import org.springframework.web.bind.annotation.PostMapping;
import org.springframework.web.bind.annotation.PutMapping;
import org.springframework.web.bind.annotation.RequestBody;
import org.springframework.web.bind.annotation.RequestMapping;
import org.springframework.web.bind.annotation.RequestParam;
import org.springframework.web.bind.annotation.RestController;

import io.swagger.v3.oas.annotations.Operation;
import io.swagger.v3.oas.annotations.Parameter;
import io.swagger.v3.oas.annotations.Parameters;
import io.swagger.v3.oas.annotations.tags.Tag;
import lombok.AllArgsConstructor;
import mrgreat.common.constant.Constant;
import mrgreat.common.page.PageData;
import mrgreat.common.utils.Result;
import mrgreat.common.validator.ValidatorUtils;
import mrgreat.modules.sys.dto.SysDictTypeDTO;
import mrgreat.modules.sys.service.SysDictTypeService;
import mrgreat.modules.sys.vo.SysDictTypeVO;

/**
 * KamusTipe
 *
 * @author czc
 * @since 2025-04-30
 */
@AllArgsConstructor
@RestController
@RequestMapping("/admin/dict/type")
@Tag(name = "KamusTipe")
public class SysDictTypeController {
    private final SysDictTypeService sysDictTypeService;

    @GetMapping("/page")
 @Operation(summary = "CariKamusTipe")
    @RequiresPermissions("sys:role:superAdmin")
 @Parameters({ @Parameter(name = "dictType", description = "KamusTipe"),
 @Parameter(name = "dictName", description = "KamusTipeNama"),
 @Parameter(name = Constant.PAGE, description = ", 1", required = true),
 @Parameter(name = Constant.LIMIT, description = "", required = true) })
    public Result<PageData<SysDictTypeVO>> page(@Parameter(hidden = true) @RequestParam Map<String, Object> params) {
        ValidatorUtils.validateEntity(params);
        PageData<SysDictTypeVO> page = sysDictTypeService.page(params);
        return new Result<PageData<SysDictTypeVO>>().ok(page);
    }

    @GetMapping("/{id}")
 @Operation(summary = "AmbilKamusTipeDetail")
    @RequiresPermissions("sys:role:superAdmin")
    public Result<SysDictTypeVO> get(@PathVariable("id") Long id) {
        SysDictTypeVO vo = sysDictTypeService.get(id);
        return new Result<SysDictTypeVO>().ok(vo);
    }

    @PostMapping("/save")
 @Operation(summary = "SimpanKamusTipe")
    @RequiresPermissions("sys:role:superAdmin")
    public Result<Void> save(@RequestBody SysDictTypeDTO dto) {
 // ParameterValidasi
        ValidatorUtils.validateEntity(dto);

        sysDictTypeService.save(dto);
        return new Result<>();
    }

    @PutMapping("/update")
 @Operation(summary = "UbahKamusTipe")
    @RequiresPermissions("sys:role:superAdmin")
    public Result<Void> update(@RequestBody SysDictTypeDTO dto) {
 // ParameterValidasi
        ValidatorUtils.validateEntity(dto);

        sysDictTypeService.update(dto);
        return new Result<>();
    }

    @PostMapping("/delete")
 @Operation(summary = "HapusKamusTipe")
    @RequiresPermissions("sys:role:superAdmin")
 @Parameter(name = "ids", description = "ID", required = true)
    public Result<Void> delete(@RequestBody Long[] ids) {
        sysDictTypeService.delete(ids);
        return new Result<>();
    }
}
