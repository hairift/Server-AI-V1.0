import { log } from '../../utils/logger.js?v=0205';

// WebSocket Koneksi
export async function webSocketConnect(otaUrl, config) {

    if (!validateConfig(config)) {
        return;
    }

 // KirimOTAPermintaanAmbilwebsocket
    const otaResult = await sendOTA(otaUrl, config);
    if (!otaResult) {
 log('OTAServerAmbil', 'error');
        return;
    }

 // OTAResponswebsocket
    const { websocket } = otaResult;
    if (!websocket || !websocket.url) {
 log('OTAResponswebsocket', 'error');
        return;
    }

 // OTAwebsocket URL
    let connUrl = new URL(websocket.url);

 // tokenParameter(OTAResponsAmbil)
    if (websocket.token) {
        if (websocket.token.startsWith("Bearer ")) {
            connUrl.searchParams.append('authorization', websocket.token);
        } else {
            connUrl.searchParams.append('authorization', 'Bearer ' + websocket.token);
        }
    }

 // AutentikasiParameter()
    connUrl.searchParams.append('device-id', config.deviceId);
    connUrl.searchParams.append('client-id', config.clientId);

    const wsurl = connUrl.toString()

 log(`sedang Koneksi: ${wsurl}`, 'info');

    if (wsurl) {
        document.getElementById('serverUrl').value = wsurl;
    }

    return new WebSocket(connUrl.toString());
}

// VerifikasiKonfigurasi
function validateConfig(config) {
    if (!config.deviceMac) {
 log('PerangkatMACAlamattidak boleh kosong', 'error');
        return false;
    }
    if (!config.clientId) {
 log('KlienIDtidak boleh kosong', 'error');
        return false;
    }
    return true;
}

// OTAKirimPermintaan, VerifikasiStatus, ResponsData
async function sendOTA(otaUrl, config) {
    try {
        const res = await fetch(otaUrl, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json',
                'Device-Id': config.deviceId,
                'Client-Id': config.clientId
            },
            body: JSON.stringify({
                version: 0,
                uuid: '',
                application: {
                    name: 'mrgreat-web-test',
                    version: '1.0.0',
                    compile_time: '2025-04-16 10:00:00',
                    idf_version: '4.4.3',
                    elf_sha256: '1234567890abcdef1234567890abcdef1234567890abcdef'
                },
                ota: { label: 'mrgreat-web-test' },
                board: {
                    type: config.deviceName,
                    ssid: 'mrgreat-web-test',
                    rssi: 0,
                    channel: 0,
                    ip: '192.168.1.1',
                    mac: config.deviceMac
                },
                flash_size: 0,
                minimum_free_heap_size: 0,
                mac_address: config.deviceMac,
                chip_model_name: '',
                chip_info: { model: 0, cores: 0, revision: 0, features: 0 },
                partition_table: [{ label: '', type: 0, subtype: 0, address: 0, size: 0 }]
            })
        });

        if (!res.ok) throw new Error(`${res.status} ${res.statusText}`);

        const result = await res.json();
 return result; // ResponsData
    } catch (err) {
 return null; // Gagalnull
    }
}