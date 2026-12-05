package mrgreat.common.annotation;

import java.lang.annotation.Documented;
import java.lang.annotation.ElementType;
import java.lang.annotation.Retention;
import java.lang.annotation.RetentionPolicy;
import java.lang.annotation.Target;

/**
 * Data
 * Copyright (c) All rights reserved.
 * Website: https://www.renren.io
 */
@Target(ElementType.METHOD)
@Retention(RetentionPolicy.RUNTIME)
@Documented
public @interface DataFilter {
    /**
 * 
     */
    String tableAlias() default "";

    /**
 * PenggunaID
     */
    String userId() default "creator";

    /**
 * ID
     */
    String deptId() default "dept_id";

}