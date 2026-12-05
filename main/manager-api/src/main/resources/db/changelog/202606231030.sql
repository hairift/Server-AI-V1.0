-- PerbaruiEdgeTTSPenyedia, , Konfigurasi
UPDATE `ai_model_provider`
SET fields = '[{"key":"voice","label":"Suara","type":"string"},{"key":"output_dir","label":"Direktori","type":"string"},{"key":"rate","label":"(-100~100)","type":"number"},{"key":"volume","label":"(0~100)","type":"number"},{"key":"pitch","label":"(-100~100)","type":"number"}]'
WHERE id = 'SYSTEM_TTS_edge';

UPDATE `ai_model_config` SET
`remark` = 'EdgeTTSKonfigurasi: 
1. Edge TTS
2. BahasaSuara
3. , Daftar
4. Koneksi
5. BerkasSimpantmp/Direktori
6. : -100~100, 0
7. : 0~100, 50
8. : -100~100, 0' WHERE `id` = 'TTS_EdgeTTS';
