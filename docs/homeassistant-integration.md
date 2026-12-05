> **MrGreat Server (Server-AI-V1.0)** | Universitas Catur Insan Cendekia (UCIC) | Pencipta: Muhammad Arif Triyana

# Integrasi Smart Home (Home Assistant)

MrGreat Server dapat mengendalikan lampu, saklar, dan perangkat IoT melalui API Home Assistant.

Tambahkan kredensial Long-Lived Access Token Anda pada `config.yaml`:
```yaml
plugins:
  home_assistant:
    base_url: http://homeassistant.local:8123
    api_key: "token-home-assistant-anda"
    devices:
      - "Ruang Lab,Lampu Utama,switch.lampu_lab"
```
