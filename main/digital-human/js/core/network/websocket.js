// WebSocketPesanProses
import { getConfig, saveConnectionUrls } from '../../config/manager.js?v=0205';
import { uiController } from '../../ui/controller.js?v=0205';
import { log } from '../../utils/logger.js?v=0205';
import { getAudioPlayer } from '../audio/player.js?v=0205';
import { getAudioRecorder } from '../audio/recorder.js?v=0205';
import { executeMcpTool, getMcpTools, setWebSocket as setMcpWebSocket } from '../mcp/tools.js?v=0205';
import { webSocketConnect } from './ota-connector.js?v=0205';

// WebSocketProses
export class WebSocketHandler {
    constructor() {
        this.websocket = null;
        this.onConnectionStateChange = null;
        this.onRecordButtonStateChange = null;
        this.onSessionStateChange = null;
        this.onSessionEmotionChange = null;
 this.onChatMessage = null; // Tambah: Pesan
        this.currentSessionId = null;
        this.isRemoteSpeaking = false;
    }

 // KirimhelloPesan
    async sendHelloMessage() {
        if (!this.websocket || this.websocket.readyState !== WebSocket.OPEN) return false;

        try {
            const config = getConfig();

            const helloMessage = {
                type: 'hello',
                device_id: config.deviceId,
                device_name: config.deviceName,
                device_mac: config.deviceMac,
                token: config.token,
                features: {
                    mcp: true,
                    emoji: config.emojiEnabled
                }
            };

 log('KirimhelloPesan', 'info');
            this.websocket.send(JSON.stringify(helloMessage));

            return new Promise(resolve => {
                const timeout = setTimeout(() => {
 log('helloResponsHabis waktu', 'error');
 log(': Silakan "Autentikasi"Koneksi', 'info');
                    resolve(false);
                }, 5000);

                const onMessageHandler = (event) => {
                    try {
                        const response = JSON.parse(event.data);
                        if (response.type === 'hello' && response.session_id) {
 log(`ServerBerhasil, ID: ${response.session_id}`, 'success');
                            clearTimeout(timeout);
                            this.websocket.removeEventListener('message', onMessageHandler);
                            resolve(true);
                        }
                    } catch (e) {
 // JSONPesan
                    }
                };

                this.websocket.addEventListener('message', onMessageHandler);
            });
        } catch (error) {
 log(`KirimhelloPesanKesalahan: ${error.message}`, 'error');
            return false;
        }
    }

    _sendWakeupMessages(sessionId) {
        if (!this.websocket || this.websocket.readyState !== WebSocket.OPEN) return;

        // listen detect
        this.websocket.send(JSON.stringify({
            session_id: sessionId,
            type: 'listen',
            state: 'detect',
 text: ', '
        }));
 log('Kirimlisten detectPesan, : , ', 'info');

 // listen start: 
        this.websocket.send(JSON.stringify({
            session_id: sessionId,
            type: 'listen',
            state: 'start',
            mode: 'auto'
        }));
 log('Kirimlisten startPesan', 'info');
    }

 // ProsesTeksPesan
    handleTextMessage(message) {
        if (message.type === 'hello') {
 log(`Server: ${JSON.stringify(message, null, 2)}`, 'success');
            window.cameraAvailable = true;
 log('Koneksi berhasil, ', 'success');
            uiController.updateDialButton(true);

            this._sendWakeupMessages(message.session_id);

            uiController.startAIChatSession();
        } else if (message.type === 'tts') {
            this.handleTTSMessage(message);
        } else if (message.type === 'audio') {
 log(`AudioPesan: ${JSON.stringify(message)}`, 'info');
        } else if (message.type === 'stt') {
 log(`Hasil: ${message.text}`, 'info');
 // Perangkat
 if (message.text && (message.text.includes('') || message.text.includes('bind'))) {
 log('Perangkat, PerbaruiStatus', 'warning');
                window.cameraAvailable = false;
 // Tutup
                if (typeof window.stopCamera === 'function') {
                    window.stopCamera();
                }
 // PerbaruiStatus
                const cameraBtn = document.getElementById('cameraBtn');
                if (cameraBtn) {
                    cameraBtn.classList.remove('camera-active');
 cameraBtn.querySelector('.btn-text').textContent = '';
                    cameraBtn.disabled = true;
 cameraBtn.title = 'Silakan Captcha';
                }
            }
 // PesanSTTPesan
            if (this.onChatMessage && message.text) {
                this.onChatMessage(message.text, true);
            }
        } else if (message.type === 'llm') {
 log(`LLM: ${message.text}`, 'info');
 // PesanLLM
            if (this.onChatMessage && message.text) {
                this.onChatMessage(message.text, false);
            }

 // , PerbaruisessionStatusLive2D
            if (message.text && /[\u{1F300}-\u{1F9FF}]|[\u{2600}-\u{26FF}]|[\u{2700}-\u{27BF}]/u.test(message.text)) {
 // 
                const emojiMatch = message.text.match(/[\u{1F300}-\u{1F9FF}]|[\u{2600}-\u{26FF}]|[\u{2700}-\u{27BF}]/u);
                if (emojiMatch && this.onSessionEmotionChange) {
                    this.onSessionEmotionChange(emojiMatch[0]);
                }

 // Live2D
                if (message.emotion) {
 console.log(`Pesan: emotion=${message.emotion}, text=${message.text}`);
                    this.triggerLive2DEmotionAction(message.emotion);
                }
            }

 // Teks, 
 // Teks
            const textWithoutEmoji = message.text ? message.text.replace(/[\u{1F300}-\u{1F9FF}]|[\u{2600}-\u{26FF}]|[\u{2700}-\u{27BF}]/gu, '').trim() : '';
            if (textWithoutEmoji && this.onChatMessage) {
                this.onChatMessage(message.text, false);
            }
        } else if (message.type === 'mcp') {
            this.handleMCPMessage(message);
        } else {
 log(`Tidak diketahuiPesanTipe: ${message.type}`, 'info');
            if (this.onChatMessage) {
 this.onChatMessage(`Tidak diketahuiPesanTipe: ${message.type}\n${JSON.stringify(message, null, 2)}`, false);
            }
        }
    }

 // ProsesTTSPesan
    handleTTSMessage(message) {
        if (message.state === 'start') {
 log('ServerKirim', 'info');
            this.currentSessionId = message.session_id;
            this.isRemoteSpeaking = true;
            if (this.onSessionStateChange) {
                this.onSessionStateChange(true);
            }

 // MulaiLive2D
            this.startLive2DTalking();
        } else if (message.state === 'sentence_start') {
 log(`ServerKirim: ${message.text}`, 'info');
            this.ttsSentenceCount = (this.ttsSentenceCount || 0) + 1;

            if (message.text && this.onChatMessage) {
                this.onChatMessage(message.text, false);
            }

 // 
            const live2dManager = window.chatApp?.live2dManager;
            if (live2dManager && !live2dManager.isTalking) {
                this.startLive2DTalking();
            }
        } else if (message.state === 'sentence_end') {
 log(`: ${message.text}`, 'info');

 // , Hentikan
        } else if (message.state === 'stop') {
 log('Server, Audio', 'info');

 // AudioHentikan
            const audioPlayer = getAudioPlayer();
            audioPlayer.clearAllAudio();

            this.isRemoteSpeaking = false;
            if (this.onRecordButtonStateChange) {
                this.onRecordButtonStateChange(false);
            }
            if (this.onSessionStateChange) {
                this.onSessionStateChange(false);
            }

 // HentikanLive2D, 
            setTimeout(() => {
                this.stopLive2DTalking();
 this.ttsSentenceCount = 0; // 
 }, 1000); // 1, 
        }
    }

 // MulaiLive2D
    startLive2DTalking() {
        try {
 // AmbilLive2D
            const live2dManager = window.chatApp?.live2dManager;
            if (live2dManager && live2dManager.live2dModel) {
 // Audio
                live2dManager.startTalking();
 log('Live2DMulai', 'info');
            }
        } catch (error) {
 log(`MulaiLive2DGagal: ${error.message}`, 'error');
        }
    }

 // HentikanLive2D
    stopLive2DTalking() {
        try {
            const live2dManager = window.chatApp?.live2dManager;
            if (live2dManager) {
                live2dManager.stopTalking();
 log('Live2DHentikan', 'info');
            }
        } catch (error) {
 log(`HentikanLive2DGagal: ${error.message}`, 'error');
        }
    }

 // InisialisasiLive2DAudio
    initializeLive2DAudioAnalyzer() {
        try {
            const live2dManager = window.chatApp?.live2dManager;
            if (live2dManager) {
 // InisialisasiAudio(Audio)
                if (live2dManager.initializeAudioAnalyzer()) {
 log('Live2DAudioInisialisasi, KoneksiAudio', 'success');
                } else {
 log('Live2DAudioGagal diinisialisasi, ', 'warning');
                }
            }
        } catch (error) {
 log(`InisialisasiLive2DAudioGagal: ${error.message}`, 'error');
        }
    }

 // ProsesMCPPesan
    handleMCPMessage(message) {
        const payload = message.payload || {};
 log(`Server: ${JSON.stringify(message)}`, 'info');

        if (payload.method === 'tools/list') {
            const tools = getMcpTools();

            const replyMessage = JSON.stringify({
                "session_id": message.session_id || "",
                "type": "mcp",
                "payload": {
                    "jsonrpc": "2.0",
                    "id": payload.id,
                    "result": {
                        "tools": tools
                    }
                }
            });
 log(`Klien: ${replyMessage}`, 'info');
            this.websocket.send(replyMessage);
 log(`MCPDaftar: ${tools.length} `, 'info');

        } else if (payload.method === 'tools/call') {
            const toolName = payload.params?.name;
            const toolArgs = payload.params?.arguments;

 log(`: ${toolName} Parameter: ${JSON.stringify(toolArgs)}`, 'info');

            executeMcpTool(toolName, toolArgs).then(result => {
                const replyMessage = JSON.stringify({
                    "session_id": message.session_id || "",
                    "type": "mcp",
                    "payload": {
                        "jsonrpc": "2.0",
                        "id": payload.id,
                        "result": {
                            "content": [
                                {
                                    "type": "text",
                                    "text": JSON.stringify(result)
                                }
                            ],
                            "isError": false
                        }
                    }
                });

 log(`Klien: ${replyMessage}`, 'info');
                this.websocket.send(replyMessage);
            }).catch(error => {
 log(`Gagal: ${error.message}`, 'error');
                const errorReply = JSON.stringify({
                    "session_id": message.session_id || "",
                    "type": "mcp",
                    "payload": {
                        "jsonrpc": "2.0",
                        "id": payload.id,
                        "error": {
                            "code": -32603,
                            "message": error.message
                        }
                    }
                });
                this.websocket.send(errorReply);
            });
        } else if (payload.method === 'initialize') {
 log(`InisialisasiPermintaan: ${JSON.stringify(payload.params)}`, 'info');
 // SimpanAlamat
            const visionUrl = document.getElementById('visionUrl');
            const visionConfig = payload?.params?.capabilities?.vision;
            if (visionConfig && typeof visionConfig === 'object' && visionConfig.url && visionConfig.token) {
                const visionConfigStr = JSON.stringify(visionConfig);
                localStorage.setItem('xz_tester_vision', visionConfigStr);
                if (visionUrl) visionUrl.value = visionConfig.url;
            } else {
                localStorage.removeItem('xz_tester_vision');
                if (visionUrl) visionUrl.value = '';
            }

            const replyMessage = JSON.stringify({
                "session_id": message.session_id || "",
                "type": "mcp",
                "payload": {
                    "jsonrpc": "2.0",
                    "id": payload.id,
                    "result": {
                        "protocolVersion": "2024-11-05",
                        "capabilities": {
                            "tools": {}
                        },
                        "serverInfo": {
                            "name": "mrgreat-web-test",
                            "version": "2.1.0"
                        }
                    }
                }
            });
 log(`InisialisasiRespons`, 'info');
            this.websocket.send(replyMessage);
        } else {
 log(`Tidak diketahuiMCP: ${payload.method}`, 'warning');
        }
    }

 // ProsesPesan
    async handleBinaryMessage(data) {
        try {
            let arrayBuffer;
            if (data instanceof ArrayBuffer) {
                arrayBuffer = data;
            } else if (data instanceof Blob) {
                arrayBuffer = await data.arrayBuffer();
 log(`BlobAudioData, : ${arrayBuffer.byteLength}`, 'debug');
            } else {
 log(`Tidak diketahuiTipeData: ${typeof data}`, 'warning');
                return;
            }

            const opusData = new Uint8Array(arrayBuffer);
            const audioPlayer = getAudioPlayer();
            audioPlayer.enqueueAudioData(opusData);
        } catch (error) {
 log(`ProsesPesan: ${error.message}`, 'error');
        }
    }

 // KoneksiWebSocketServer
    async connect() {
        const config = getConfig();
 log('sedang OTAStatus...', 'info');
        saveConnectionUrls();

        try {
            const otaUrl = document.getElementById('otaUrl').value.trim();
            const ws = await webSocketConnect(otaUrl, config);
            if (ws === undefined) {
                return false;
            }
            this.websocket = ws;

 // TerimaDataTipeArrayBuffer
            this.websocket.binaryType = 'arraybuffer';

 // MCP WebSocket 
            setMcpWebSocket(this.websocket);

 // WebSocket
            const audioRecorder = getAudioRecorder();
            audioRecorder.setWebSocket(this.websocket);

            this.setupEventHandlers();

            return true;
        } catch (error) {
 log(`KoneksiKesalahan: ${error.message}`, 'error');
            if (this.onConnectionStateChange) {
                this.onConnectionStateChange(false);
            }
            return false;
        }
    }

 // Proses
    setupEventHandlers() {
        this.websocket.onopen = async () => {
            const url = document.getElementById('serverUrl').value;
 log(`KoneksiServer: ${url}`, 'success');

            if (this.onConnectionStateChange) {
                this.onConnectionStateChange(true);
            }

 // Koneksi berhasil, DefaultStatus
            this.isRemoteSpeaking = false;
            if (this.onSessionStateChange) {
                this.onSessionStateChange(false);
            }

 // WebSocketKoneksi berhasilInisialisasiLive2DAudio
            this.initializeLive2DAudioAnalyzer();

            await this.sendHelloMessage();
        };

        this.websocket.onclose = () => {
 log('Koneksi', 'info');

            if (this.onConnectionStateChange) {
                this.onConnectionStateChange(false);
            }

            const audioRecorder = getAudioRecorder();
            audioRecorder.stop();

 // Tutup
            if (typeof window.stopCamera === 'function') {
                window.stopCamera();
            }

 // 
            const cameraContainer = document.getElementById('cameraContainer');
            if (cameraContainer) {
                cameraContainer.classList.remove('active');
            }
        };

        this.websocket.onerror = (error) => {
 log(`WebSocketKesalahan: ${error.message || 'Tidak diketahuiKesalahan'}`, 'error');
 uiController.addChatMessage(`⚠️ WebSocketKesalahan: ${error.message || 'Tidak diketahuiKesalahan'}`, false);
            if (this.onConnectionStateChange) {
                this.onConnectionStateChange(false);
            }
        };

        this.websocket.onmessage = (event) => {
            try {
                if (typeof event.data === 'string') {
                    const message = JSON.parse(event.data);
                    this.handleTextMessage(message);
                } else {
                    this.handleBinaryMessage(event.data);
                }
            } catch (error) {
 log(`WebSocketPesanProsesKesalahan: ${error.message}`, 'error');
 // addMessage, conversationDivtidak ditemukan
 // KesalahanPesan
            }
        };
    }

 // Koneksi
    disconnect() {
        if (!this.websocket) return;

        this.websocket.close();
        const audioRecorder = getAudioRecorder();
        audioRecorder.stop();

 // Tutup
        if (typeof window.stopCamera === 'function') {
            window.stopCamera();
        }

 // 
        const cameraContainer = document.getElementById('cameraContainer');
        if (cameraContainer) {
            cameraContainer.classList.remove('active');
        }
    }

 // KirimTeksPesan
    sendTextMessage(text) {
        if (text === '' || !this.websocket || this.websocket.readyState !== WebSocket.OPEN) {
            return false;
        }

        try {
 // sedang , KirimPesan
            if (this.isRemoteSpeaking && this.currentSessionId) {
                const abortMessage = {
                    session_id: this.currentSessionId,
                    type: 'abort',
                    reason: 'wake_word_detected'
                };
                this.websocket.send(JSON.stringify(abortMessage));
 log('KirimPesan', 'info');
            }

            const listenMessage = {
                type: 'listen',
                state: 'detect',
                text: text
            };

            this.websocket.send(JSON.stringify(listenMessage));
 log(`KirimTeksPesan: ${text}`, 'info');

            return true;
        } catch (error) {
 log(`KirimPesanKesalahan: ${error.message}`, 'error');
            return false;
        }
    }

    /**
 * Live2D
 * @param {string} emotion - Nama
     */
    triggerLive2DEmotionAction(emotion) {
        try {
            const live2dManager = window.chatApp?.live2dManager;
            if (live2dManager && typeof live2dManager.triggerEmotionAction === 'function') {
                live2dManager.triggerEmotionAction(emotion);
 log(`Live2D: ${emotion}`, 'info');
            } else {
 log(`Live2D: Live2D`, 'warning');
            }
        } catch (error) {
 log(`Live2DGagal: ${error.message}`, 'error');
        }
    }

 // AmbilWebSocket
    getWebSocket() {
        return this.websocket;
    }

 // Koneksi
    isConnected() {
        return this.websocket && this.websocket.readyState === WebSocket.OPEN;
    }
}

// Buat
let wsHandlerInstance = null;

export function getWebSocketHandler() {
    if (!wsHandlerInstance) {
        wsHandlerInstance = new WebSocketHandler();
    }
    return wsHandlerInstance;
}
