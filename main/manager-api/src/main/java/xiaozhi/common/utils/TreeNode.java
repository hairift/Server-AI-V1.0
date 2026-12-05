package xiaozhi.common.utils;

import java.io.Serializable;
import java.util.ArrayList;
import java.util.List;

import lombok.Data;

/**
 * , , 
 * Copyright (c) All rights reserved.
 * Website: https://www.renren.io
 */
@Data
public class TreeNode<T> implements Serializable {

    /**
 * 
     */
    private Long id;
    /**
 * ID
     */
    private Long pid;
    /**
 * Daftar
     */
    private List<T> children = new ArrayList<>();

}