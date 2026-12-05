-- DaftarParameter
delete from sys_params where id in (108, 109, 110, 111, 112, 113, 114, 115);
delete from sys_params where id in (610, 611, 612, 613);
INSERT INTO sys_params
(id, param_code, param_value, value_type, param_type, remark, creator, create_date, updater, update_date)
    VALUES
(108, 'server.name', 'mrgreat-server', 'string', 1, 'Nama', NULL, NULL, NULL, NULL),
(109, 'server.beian_icp_num', 'null', 'string', 1, 'icp, null', NULL, NULL, NULL, NULL),
(110, 'server.beian_ga_num', 'null', 'string', 1, ', null', NULL, NULL, NULL, NULL),
(111, 'server.enable_mobile_register', 'false', 'boolean', 1, 'AktifkanDaftar', NULL, NULL, NULL, NULL),
(112, 'server.sms_max_send_count', '10', 'number', 1, 'Kirim', NULL, NULL, NULL, NULL),
(610, 'aliyun.sms.access_key_id', '', 'string', 1, 'access_key', NULL, NULL, NULL, NULL),
(611, 'aliyun.sms.access_key_secret', '', 'string', 1, 'access_key_secret', NULL, NULL, NULL, NULL),
(612, 'aliyun.sms.sign_name', '', 'string', 1, '', NULL, NULL, NULL, NULL),
(613, 'aliyun.sms.sms_code_template_code', '', 'string', 1, 'Template', NULL, NULL, NULL, NULL);

update sys_params set remark = 'Daftar' where param_code = 'server.allow_user_register';

-- Kamus
-- TipeKamusTipe
delete from `sys_dict_type` where `id` = 102;
INSERT INTO `sys_dict_type` (`id`, `dict_type`, `dict_name`, `remark`, `sort`, `creator`, `create_date`, `updater`, `update_date`) VALUES 
(102, 'MOBILE_AREA', '', 'Kamus', 0, 1, NOW(), 1, NOW());

-- TipeKamusData
delete from `sys_dict_data` where `dict_type_id` = 102;
INSERT INTO `sys_dict_data` (`id`, `dict_type_id`, `dict_label`, `dict_value`, `remark`, `sort`, `creator`, `create_date`, `updater`, `update_date`) VALUES 
(102001, 102, '', '+86', '', 1, 1, NOW(), 1, NOW()),
(102002, 102, '', '+852', '', 2, 1, NOW(), 1, NOW()),
(102003, 102, '', '+853', '', 3, 1, NOW(), 1, NOW()),
(102004, 102, '', '+886', '', 4, 1, NOW(), 1, NOW()),
(102005, 102, '/', '+1', '/', 5, 1, NOW(), 1, NOW()),
(102006, 102, '', '+44', '', 6, 1, NOW(), 1, NOW()),
(102007, 102, '', '+33', '', 7, 1, NOW(), 1, NOW()),
(102008, 102, '', '+39', '', 8, 1, NOW(), 1, NOW()),
(102009, 102, '', '+49', '', 9, 1, NOW(), 1, NOW()),
(102010, 102, '', '+48', '', 10, 1, NOW(), 1, NOW()),
(102011, 102, '', '+41', '', 11, 1, NOW(), 1, NOW()),
(102012, 102, '', '+34', '', 12, 1, NOW(), 1, NOW()),
(102013, 102, '', '+45', '', 13, 1, NOW(), 1, NOW()),
(102014, 102, '', '+60', '', 14, 1, NOW(), 1, NOW()),
(102015, 102, '', '+61', '', 15, 1, NOW(), 1, NOW()),
(102016, 102, '', '+62', '', 16, 1, NOW(), 1, NOW()),
(102017, 102, '', '+63', '', 17, 1, NOW(), 1, NOW()),
(102018, 102, '', '+64', '', 18, 1, NOW(), 1, NOW()),
(102019, 102, '', '+65', '', 19, 1, NOW(), 1, NOW()),
(102020, 102, '', '+66', '', 20, 1, NOW(), 1, NOW()),
(102021, 102, '', '+81', '', 21, 1, NOW(), 1, NOW()),
(102022, 102, '', '+82', '', 22, 1, NOW(), 1, NOW()),
(102023, 102, '', '+84', '', 23, 1, NOW(), 1, NOW()),
(102024, 102, '', '+91', '', 24, 1, NOW(), 1, NOW()),
(102025, 102, '', '+92', '', 25, 1, NOW(), 1, NOW()),
(102026, 102, '', '+234', '', 26, 1, NOW(), 1, NOW()),
(102027, 102, '', '+880', '', 27, 1, NOW(), 1, NOW()),
(102028, 102, '', '+966', '', 28, 1, NOW(), 1, NOW()),
(102029, 102, '', '+971', '', 29, 1, NOW(), 1, NOW()),
(102030, 102, '', '+55', '', 30, 1, NOW(), 1, NOW()),
(102031, 102, '', '+52', '', 31, 1, NOW(), 1, NOW()),
(102032, 102, '', '+56', '', 32, 1, NOW(), 1, NOW()),
(102033, 102, '', '+54', '', 33, 1, NOW(), 1, NOW()),
(102034, 102, '', '+20', '', 34, 1, NOW(), 1, NOW()),
(102035, 102, '', '+27', '', 35, 1, NOW(), 1, NOW()),
(102036, 102, '', '+254', '', 36, 1, NOW(), 1, NOW()),
(102037, 102, '', '+255', '', 37, 1, NOW(), 1, NOW()),
(102038, 102, '', '+7', '', 38, 1, NOW(), 1, NOW());
