package mrgreat.modules.config.init;

import org.springframework.beans.factory.annotation.Autowired;
import org.springframework.context.annotation.Configuration;
import org.springframework.context.annotation.DependsOn;

import jakarta.annotation.PostConstruct;
import mrgreat.common.constant.Constant;
import mrgreat.common.redis.RedisKeys;
import mrgreat.common.redis.RedisUtils;
import mrgreat.modules.config.service.ConfigService;
import mrgreat.modules.device.service.DeviceAddressBookService;
import mrgreat.modules.sys.service.SysParamsService;

@Configuration
@DependsOn("liquibase")
public class SystemInitConfig {

    @Autowired
    private SysParamsService sysParamsService;

    @Autowired
    private ConfigService configService;

    @Autowired
    private RedisUtils redisUtils;

    @Autowired
    private DeviceAddressBookService deviceAddressBookService;

    @PostConstruct
    public void init() {
 // 
        String redisVersion = (String) redisUtils.get(RedisKeys.getVersionKey());
        if (!Constant.VERSION.equals(redisVersion)) {
 // , Redis
            redisUtils.emptyAll();
 // 
            redisUtils.set(RedisKeys.getVersionKey(), Constant.VERSION);
        }

        sysParamsService.initServerSecret();
        configService.getConfig(false);

 // InisialisasiPerangkatCache
        deviceAddressBookService.refreshCache();
    }
}