> **MrGreat Server (Server-AI-V1.0)** | Universitas Catur Insan Cendekia (UCIC) | Pencipta: Muhammad Arif Triyana

# Mengaktifkan Endpoint MCP pada MrGreat Server

Model Context Protocol (MCP) memungkinkan MrGreat Server memanggil alat eksternal (Smart Home, RAG Kampus, Web Search, dll.) secara terstruktur.

Atur alamat MCP pada `main/mrgreat-server/config.yaml`:
```yaml
mcp_endpoint: "ws://<host>:8004/mcp/?token=<token-anda>"
mcp_forward_speaker: true
```
