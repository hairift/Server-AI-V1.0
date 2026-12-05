> **MrGreat Server (Server-AI-V1.0)** | Universitas Catur Insan Cendekia (UCIC) | Pencipta: Muhammad Arif Triyana

# Integrasi Klien & Plugin MCP

MrGreat Server mendukung pemanggilan fungsi (function calling) bawaan di `main/mrgreat-server/plugins_func/functions/` sekaligus integrasi endpoint MCP eksternal melalui WebSocket (`port 8004`).

Plugin bawaan yang aktif secara default:
- `search_campus_knowledge`: Pencarian basis pengetahuan resmi UCIC & dokumen pengguna.
- `get_time`: Informasi waktu lokal WIB/WITA/WIT.
- `get_weather`: Prakiraan cuaca.
- `play_music`: Pemutar musik dari direktori `main/mrgreat-server/music/`.
- `web_search`: Pencarian internet real-time (Tavily / Serply).
- `handle_exit_intent`: Penutupan sesi percakapan dengan sopan.
