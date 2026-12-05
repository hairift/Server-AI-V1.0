-- Konsol Web MrGreatAktifkan
update `sys_params` set param_value = 'MrGreat;;;;;;;;;;' where param_code = 'wakeup_words';
update `sys_params` set param_value = 'true' where param_code = 'enable_wakeup_words_response_cache';
