> **MrGreat Server (Server-AI-V1.0)** | Universitas Catur Insan Cendekia (UCIC) | Pencipta: Muhammad Arif Triyana

# Integrasi MQTT + UDP Audio Gateway

Untuk skala besar atau koneksi jaringan seluler (4G) yang tidak stabil, Anda dapat mengaktifkan `mrgreat-mqtt-gateway` (Port MQTT `1883`, Port UDP Audio `8884`, dan Command API `8007`).

Konfigurasikan pada `config.yaml`:
```yaml
server:
  mqtt_gateway: "host-anda:1883"
  mqtt_signature_key: "kunci-rahasia-anda"
```
