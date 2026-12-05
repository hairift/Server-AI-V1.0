import BlockingQueue from '../../utils/blocking-queue.js?v=0205';
import { log } from '../../utils/logger.js?v=0205';

// Audio
export class StreamingContext {
    constructor(opusDecoder, audioContext, sampleRate, channels, minAudioDuration) {
        this.opusDecoder = opusDecoder;
        this.audioContext = audioContext;

 // AudioParameter
        this.sampleRate = sampleRate;
        this.channels = channels;
        this.minAudioDuration = minAudioDuration;

 // InisialisasiAntreanStatus
 this.queue = []; // PCMAntrean. sedang 
 this.activeQueue = new BlockingQueue(); // PCMAntrean. 
 this.pendingAudioBufferQueue = []; // ProsesCacheAntrean
 this.audioBufferQueue = new BlockingQueue(); // CacheAntrean
 this.playing = false; // sedang 
 this.endOfStream = false; // 
 this.source = null; // Audio
 this.totalSamples = 0; // 
 this.lastPlayTime = 0; // Waktu
 this.scheduledEndTime = 0; // AudioWaktu

 // Inisialisasi(Live2D)
        this.analyser = this.audioContext.createAnalyser();
        this.analyser.fftSize = 256;
    }

 // CacheAudio
    pushAudioBuffer(item) {
        this.audioBufferQueue.enqueue(...item);
    }

 // AmbilProsesCacheAntrean, Thread: audioBufferQueuePerbaruiStatus
    async getPendingAudioBufferQueue() {
 // DataAmbil
        const data = await this.audioBufferQueue.dequeue();
 // ProsesAntrean
        this.pendingAudioBufferQueue = data;
    }

 // Ambilsedang PCMAntrean, Thread: activeQueuePerbaruiStatus
    async getQueue(minSamples) {
        const num = minSamples - this.queue.length > 0 ? minSamples - this.queue.length : 1;

 // DataAmbil
        const tempArray = await this.activeQueue.dequeue(num);
        this.queue.push(...tempArray);
    }

 // Int16AudioDataFloat32AudioData
    convertInt16ToFloat32(int16Data) {
        const float32Data = new Float32Array(int16Data.length);
        for (let i = 0; i < int16Data.length; i++) {
 // [-32768,32767][-1,1], 32768.0
            float32Data[i] = int16Data[i] / 32768.0;
        }
        return float32Data;
    }

 // Ambil
    getPendingDecodeCount() {
        return this.audioBufferQueue.length + this.pendingAudioBufferQueue.length;
    }

 // Ambil(, 960)
    getPendingPlayCount() {
 // Antrean
        const queuedSamples = this.activeQueue.length + this.queue.length;

 // (Web Audio)
        let scheduledSamples = 0;
        if (this.playing && this.scheduledEndTime) {
            const currentTime = this.audioContext.currentTime;
            const remainingTime = Math.max(0, this.scheduledEndTime - currentTime);
            scheduledSamples = Math.floor(remainingTime * this.sampleRate);
        }

        const totalSamples = queuedSamples + scheduledSamples;
        return Math.ceil(totalSamples / 960);
    }

 // Audio
    clearAllBuffers() {
 log('Audio', 'info');

 // Antrean(clear)
        this.audioBufferQueue.clear();
        this.pendingAudioBufferQueue = [];
        this.activeQueue.clear();
        this.queue = [];

 // HentikanAudio
        if (this.source) {
            try {
                this.source.stop();
                this.source.disconnect();
            } catch (e) {
 // HentikanKesalahan
            }
            this.source = null;
        }

 // Status
        this.playing = false;
        this.scheduledEndTime = this.audioContext.currentTime;
        this.totalSamples = 0;

 log('Audio', 'success');
    }

 // Ambil(Live2D)
    getAnalyser() {
        return this.analyser;
    }

 // OpusDataPCM
    async decodeOpusFrames() {
        if (!this.opusDecoder) {
 log('OpusInisialisasi, ', 'error');
            return;
        } else {
 log('OpusMulai', 'info');
        }

        while (true) {
            let decodedSamples = [];
            for (const frame of this.pendingAudioBufferQueue) {
                try {
 // Opus
                    const frameData = this.opusDecoder.decode(frame);
                    if (frameData && frameData.length > 0) {
 // Float32
                        const floatData = this.convertInt16ToFloat32(frameData);
 // 
                        for (let i = 0; i < floatData.length; i++) {
                            decodedSamples.push(floatData[i]);
                        }
                    }
                } catch (error) {
 log("OpusGagal: " + error.message, 'error');
                }
            }

            if (decodedSamples.length > 0) {
 // 
                for (let i = 0; i < decodedSamples.length; i++) {
                    this.activeQueue.enqueue(decodedSamples[i]);
                }
                this.totalSamples += decodedSamples.length;
            } else {
 log('Berhasil', 'warning');
            }
            await this.getPendingAudioBufferQueue();
        }
    }

 // Audio
    async startPlaying() {
 this.scheduledEndTime = this.audioContext.currentTime; // AudioWaktu

        while (true) {
 // : 
            const minSamples = this.sampleRate * this.minAudioDuration * 2;
            if (!this.playing && this.queue.length < minSamples) {
                await this.getQueue(minSamples);
            }
            this.playing = true;

 // AntreanAudio, 
            while (this.playing && this.queue.length > 0) {
 // 120msAudio(2Opus)
                const playDuration = 0.12;
                const targetSamples = Math.floor(this.sampleRate * playDuration);
                const actualSamples = Math.min(this.queue.length, targetSamples);

                if (actualSamples === 0) break;

                const currentSamples = this.queue.splice(0, actualSamples);
                const audioBuffer = this.audioContext.createBuffer(this.channels, currentSamples.length, this.sampleRate);
                audioBuffer.copyToChannel(new Float32Array(currentSamples), 0);

 // BuatAudio
                this.source = this.audioContext.createBufferSource();
                this.source.buffer = audioBuffer;

 // Waktu
                const currentTime = this.audioContext.currentTime;
                const startTime = Math.max(this.scheduledEndTime, currentTime);

 // Koneksi
                this.source.connect(this.analyser);
                this.source.connect(this.audioContext.destination);

 log(` ${currentSamples.length} , ${(currentSamples.length / this.sampleRate).toFixed(2)} `, 'debug');
                this.source.start(startTime);

 // PerbaruiAudioWaktu
                const duration = audioBuffer.duration;
                this.scheduledEndTime = startTime + duration;
                this.lastPlayTime = startTime;

 // AntreanData, Data
                if (this.queue.length < targetSamples) {
                    break;
                }
            }

 // Data
            await this.getQueue(minSamples);
        }
    }
}

// BuatstreamingContext
export function createStreamingContext(opusDecoder, audioContext, sampleRate, channels, minAudioDuration) {
    return new StreamingContext(opusDecoder, audioContext, sampleRate, channels, minAudioDuration);
}