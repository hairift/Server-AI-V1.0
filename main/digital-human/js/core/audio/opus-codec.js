import { log } from '../../utils/logger.js?v=0205';


// OpusMuat
export function checkOpusLoaded() {
    try {
 // Module()
        if (typeof Module === 'undefined') {
 throw new Error('OpusMuat, Moduletidak ditemukan');
        }

 // Module.instance(libopus.js)
        if (typeof Module.instance !== 'undefined' && typeof Module.instance._opus_decoder_get_size === 'function') {
 // Module.instanceModule
            window.ModuleInstance = Module.instance;
 log('OpusMuatBerhasil(Module.instance)', 'success');

 // 3Status
            const statusElement = document.getElementById('scriptStatus');
            if (statusElement) statusElement.style.display = 'none';
            return;
        }

 // Module.instance, Module
        if (typeof Module._opus_decoder_get_size === 'function') {
            window.ModuleInstance = Module;
 log('OpusMuatBerhasil(Module)', 'success');

 // 3Status
            const statusElement = document.getElementById('scriptStatus');
            if (statusElement) statusElement.style.display = 'none';
            return;
        }

 throw new Error('Opus, Module');
    } catch (err) {
 log(`OpusMuatGagal, Silakan libopus.jsBerkas: ${err.message}`, 'error');
    }
}


// BuatOpus
let opusEncoder = null;
export function initOpusEncoder() {
    try {
        if (opusEncoder) {
 return opusEncoder; // Inisialisasi
        }

        if (!window.ModuleInstance) {
 log('BuatOpus: ModuleInstance', 'error');
            return;
        }

 // InisialisasiOpus
        const mod = window.ModuleInstance;
 const sampleRate = 16000; // 16kHz
 const channels = 1; // 
        const application = 2048; // OPUS_APPLICATION_VOIP = 2048

 // Buat
        opusEncoder = {
            channels: channels,
            sampleRate: sampleRate,
            frameSize: 960, // 60ms @ 16kHz = 60 * 16 = 960 samples
 maxPacketSize: 4000, // 
            module: mod,

 // Inisialisasi
            init: function () {
                try {
 // Ambil
                    const encoderSize = mod._opus_encoder_get_size(this.channels);
 log(`Opus: ${encoderSize}`, 'info');

 // 
                    this.encoderPtr = mod._malloc(encoderSize);
                    if (!this.encoderPtr) {
 throw new Error("");
                    }

 // Inisialisasi
                    const err = mod._opus_encoder_init(
                        this.encoderPtr,
                        this.sampleRate,
                        this.channels,
                        application
                    );

                    if (err < 0) {
 throw new Error(`OpusGagal diinisialisasi: ${err}`);
                    }

 // (16kbps)
                    mod._opus_encoder_ctl(this.encoderPtr, 4002, 16000); // OPUS_SET_BITRATE

 // (0-10, CPU)
                    mod._opus_encoder_ctl(this.encoderPtr, 4010, 5);     // OPUS_SET_COMPLEXITY

 // DTX ()
                    mod._opus_encoder_ctl(this.encoderPtr, 4016, 1);     // OPUS_SET_DTX

 log("OpusBerhasil diinisialisasi", 'success');
                    return true;
                } catch (error) {
                    if (this.encoderPtr) {
                        mod._free(this.encoderPtr);
                        this.encoderPtr = null;
                    }
 log(`OpusGagal diinisialisasi: ${error.message}`, 'error');
                    return false;
                }
            },

 // PCMDataOpus
            encode: function (pcmData) {
                if (!this.encoderPtr) {
                    if (!this.init()) {
                        return null;
                    }
                }

                try {
                    const mod = this.module;

 // PCMData
 const pcmPtr = mod._malloc(pcmData.length * 2); // 2/int16

 // PCMDataHEAP
                    for (let i = 0; i < pcmData.length; i++) {
                        mod.HEAP16[(pcmPtr >> 1) + i] = pcmData[i];
                    }

 // 
                    const outPtr = mod._malloc(this.maxPacketSize);

 // 
                    const encodedLen = mod._opus_encode(
                        this.encoderPtr,
                        pcmPtr,
                        this.frameSize,
                        outPtr,
                        this.maxPacketSize
                    );

                    if (encodedLen < 0) {
 throw new Error(`OpusGagal: ${encodedLen}`);
                    }

 // Data
                    const opusData = new Uint8Array(encodedLen);
                    for (let i = 0; i < encodedLen; i++) {
                        opusData[i] = mod.HEAPU8[outPtr + i];
                    }

 // 
                    mod._free(pcmPtr);
                    mod._free(outPtr);

                    return opusData;
                } catch (error) {
 log(`Opus: ${error.message}`, 'error');
                    return null;
                }
            },

 // 
            destroy: function () {
                if (this.encoderPtr) {
                    this.module._free(this.encoderPtr);
                    this.encoderPtr = null;
                }
            }
        };

        opusEncoder.init();
        return opusEncoder;
    } catch (error) {
 log(`BuatOpusGagal: ${error.message}`, 'error');
        return false;
    }
}