DROP TABLE IF EXISTS sys_user;
DROP TABLE IF EXISTS sys_params;
DROP TABLE IF EXISTS sys_user_token;
DROP TABLE IF EXISTS sys_dict_type;
DROP TABLE IF EXISTS sys_dict_data;

-- Pengguna
CREATE TABLE sys_user (
  id bigint NOT NULL COMMENT 'id',
 username varchar(50) NOT NULL COMMENT 'Pengguna',
 password varchar(100) COMMENT 'Kata Sandi',
 super_admin tinyint unsigned COMMENT ' 0: 1: ',
 status tinyint COMMENT 'Status 0: 1: ',
 create_date datetime COMMENT 'BuatWaktu',
 updater bigint COMMENT 'Perbarui',
 creator bigint COMMENT 'Buat',
 update_date datetime COMMENT 'PerbaruiWaktu',
  primary key (id),
  unique key uk_username (username)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='Pengguna';

-- PenggunaToken
CREATE TABLE sys_user_token (
  id bigint NOT NULL COMMENT 'id',
 user_id bigint NOT NULL COMMENT 'Penggunaid',
 token varchar(100) NOT NULL COMMENT 'Penggunatoken',
 expire_date datetime COMMENT 'Waktu',
 update_date datetime COMMENT 'PerbaruiWaktu',
 create_date datetime COMMENT 'BuatWaktu',
  PRIMARY KEY (id),
  UNIQUE KEY user_id (user_id),
  UNIQUE KEY token (token)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='PenggunaToken';

-- Parameter
create table sys_params
(
  id                   bigint NOT NULL COMMENT 'id',
 param_code varchar(32) COMMENT 'Parameter',
 param_value varchar(2000) COMMENT 'Parameter',
 param_type tinyint unsigned default 1 COMMENT 'Tipe 0: Parameter 1: Parameter',
 remark varchar(200) COMMENT 'Catatan',
 creator bigint COMMENT 'Buat',
 create_date datetime COMMENT 'BuatWaktu',
 updater bigint COMMENT 'Perbarui',
 update_date datetime COMMENT 'PerbaruiWaktu',
  primary key (id),
  unique key uk_param_code (param_code)
)ENGINE=InnoDB DEFAULT CHARACTER SET utf8mb4 COMMENT='Parameter';

-- KamusTipe
create table sys_dict_type
(
    id                   bigint NOT NULL COMMENT 'id',
 dict_type varchar(100) NOT NULL COMMENT 'KamusTipe',
 dict_name varchar(255) NOT NULL COMMENT 'KamusNama',
 remark varchar(255) COMMENT 'Catatan',
 sort int unsigned COMMENT '',
 creator bigint COMMENT 'Buat',
 create_date datetime COMMENT 'BuatWaktu',
 updater bigint COMMENT 'Perbarui',
 update_date datetime COMMENT 'PerbaruiWaktu',
    primary key (id),
    UNIQUE KEY(dict_type)
)ENGINE=InnoDB DEFAULT CHARACTER SET utf8mb4 COMMENT='KamusTipe';

-- KamusData
create table sys_dict_data
(
    id                   bigint NOT NULL COMMENT 'id',
 dict_type_id bigint NOT NULL COMMENT 'KamusTipeID',
 dict_label varchar(255) NOT NULL COMMENT 'Kamus',
 dict_value varchar(255) COMMENT 'Kamus',
 remark varchar(255) COMMENT 'Catatan',
 sort int unsigned COMMENT '',
 creator bigint COMMENT 'Buat',
 create_date datetime COMMENT 'BuatWaktu',
 updater bigint COMMENT 'Perbarui',
 update_date datetime COMMENT 'PerbaruiWaktu',
    primary key (id),
    unique key uk_dict_type_value (dict_type_id, dict_value),
    key idx_sort (sort)
)ENGINE=InnoDB DEFAULT CHARACTER SET utf8mb4 COMMENT='KamusData';