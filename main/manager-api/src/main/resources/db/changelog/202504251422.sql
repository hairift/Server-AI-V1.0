-- server.ota, KonfigurasiotaAlamat

delete from `sys_params` where id = 100;
delete from `sys_params` where id = 101;

delete from `sys_params` where id = 106;
INSERT INTO `sys_params` (id, param_code, param_value, value_type, param_type, remark) VALUES (106, 'server.websocket', 'null', 'string', 1, 'websocketAlamat, ;');

delete from `sys_params` where id = 107;
INSERT INTO `sys_params` (id, param_code, param_value, value_type, param_type, remark) VALUES (107, 'server.ota', 'null', 'string', 1, 'otaAlamat');


-- 
CREATE TABLE IF NOT EXISTS `ai_ota` (
  `id` varchar(32) NOT NULL COMMENT 'ID',
 `firmware_name` varchar(100) DEFAULT NULL COMMENT 'Nama',
 `type` varchar(50) DEFAULT NULL COMMENT 'Tipe',
 `version` varchar(50) DEFAULT NULL COMMENT '',
 `size` bigint DEFAULT NULL COMMENT 'Berkas()',
 `remark` varchar(500) DEFAULT NULL COMMENT 'Catatan/',
 `firmware_path` varchar(255) DEFAULT NULL COMMENT 'Path',
 `sort` int unsigned DEFAULT '0' COMMENT '',
 `updater` bigint DEFAULT NULL COMMENT 'Perbarui',
 `update_date` datetime DEFAULT NULL COMMENT 'PerbaruiWaktu',
 `creator` bigint DEFAULT NULL COMMENT 'Buat',
 `create_date` datetime DEFAULT NULL COMMENT 'BuatWaktu',
  PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='';

update ai_device set auto_update = 1;
