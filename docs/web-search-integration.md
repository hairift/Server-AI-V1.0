> **MrGreat Server (Server-AI-V1.0)** | Universitas Catur Insan Cendekia (UCIC) | Pencipta: Muhammad Arif Triyana

# Konfigurasi Pencarian Web Real-Time

MrGreat Server mendukung pencarian internet real-time melalui **Tavily** (disarankan untuk Indonesia/Global), **Serply**, **Outcrawl**, atau **SpecStream**.

```yaml
plugins:
  web_search:
    provider: "tavily"
    max_results: 5
    api_key: "tvly-your-api-key"
```
