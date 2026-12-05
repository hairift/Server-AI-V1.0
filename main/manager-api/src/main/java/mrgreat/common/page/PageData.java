package mrgreat.common.page;

import java.io.Serializable;
import java.util.List;

import io.swagger.v3.oas.annotations.media.Schema;
import lombok.Data;

/**
 * 
 * Copyright (c) All rights reserved.
 * Website: https://www.renren.io
 */
@Data
@Schema(description = "Data")
public class PageData<T> implements Serializable {
 @Schema(description = "")
    private int total;

 @Schema(description = "DaftarData")
    private List<T> list;

    /**
 * 
     *
 * @param list DaftarData
 * @param total 
     */
    public PageData(List<T> list, long total) {
        this.list = list;
        this.total = (int) total;
    }
}