DROP TABLE IF EXISTS ai_agent_voice_print;
create table ai_agent_voice_print (
 id varchar(32) NOT NULL COMMENT 'ID',
 agent_id varchar(32) NOT NULL COMMENT 'Agen AIID',
 source_name varchar(50) NOT NULL COMMENT '',
 introduce varchar(200) COMMENT 'Deskripsi',
 create_date DATETIME COMMENT 'BuatWaktu',
 creator bigint COMMENT 'Buat',
 update_date DATETIME COMMENT 'UbahWaktu',
 updater bigint COMMENT 'Ubah',
  PRIMARY KEY (id)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='Agen AI'