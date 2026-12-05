<route lang="jsonc" type="page">
{
  "layout": "default",
  "style": {
    "navigationStyle": "custom",
 "navigationBarTitleText": "Pengguna"
  }
}
</route>

<script lang="ts" setup>
import { t } from '@/i18n'

function goBack() {
  uni.navigateBack()
}
</script>

<template>
  <view class="h-screen flex flex-col bg-[#f5f8fd]">
    <wd-navbar
      :title="t('login.userAgreement')"
      safe-area-inset-top
      left-arrow
      :bordered="false"
      @click-left="goBack"
    >
      <template #left>
        <wd-icon name="arrow-left" size="18" />
      </template>
    </wd-navbar>
    <scroll-view scroll-y class="box-border flex-1 px-[30rpx] py-[30rpx]">
      <view class="rounded-[16rpx] bg-white px-[30rpx] py-[40rpx] shadow-[0_4rpx_20rpx_rgba(0,0,0,0.05)]">
        <view class="mb-[40rpx] text-center">
          <text class="text-[36rpx] text-[#1a1a1a] font-bold">
            {{ t('login.userAgreement') }}
          </text>
        </view>
        <view class="mb-[40rpx] text-center">
          <text class="text-[24rpx] text-[#666666]">
 Perbarui: 2026310
          </text>
        </view>
        <view class="mb-[32rpx]">
          <text class="text-[28rpx] text-[#333333] font-semibold">
 
          </text>
        </view>
        <view class="mb-[24rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 MrGreat Server(""). MrGreatAIPerangkat, , , , , Basis Pengetahuan, Manajemen Perangkat, Agen AI. (""""). 
          </text>
        </view>
        <view class="mb-[24rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 Daftar, Masuk, Silakan , , , , . 
          </text>
        </view>
        <view class="mb-[24rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 Daftar, Masuk, , . , Silakan Hentikan. 
          </text>
        </view>
        <view class="mb-[40rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 Perbarui, . , , . 
          </text>
        </view>

        <view class="mb-[32rpx]">
          <text class="text-[28rpx] text-[#333333] font-semibold">
 , 
          </text>
        </view>
        <view class="mb-[24rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 MrGreat Server: MrGreat Server, Konsol Web MrGreat(), API, WebSocket. 
          </text>
        </view>
        <view class="mb-[24rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 Konsol Web MrGreat: Web, Manajemen Perangkat, Agen AIKonfigurasi, Pengguna. 
          </text>
        </view>
        <view class="mb-[24rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 Pengguna: Daftar, , "". 
          </text>
        </view>
        <view class="mb-[24rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 Agen AI: BuatKonfigurasiAIPeran, Bahasa, Pengenalan Suara (ASR), Sintesis Suara (TTS), , , , Basis Pengetahuan. 
          </text>
        </view>
        <view class="mb-[40rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 Perangkat: KoneksiESP32Perangkat. 
          </text>
        </view>

        <view class="mb-[32rpx]">
          <text class="text-[28rpx] text-[#333333] font-semibold">
 , 
          </text>
        </view>
        <view class="mb-[24rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 . Konsol Web MrGreat. 
          </text>
        </view>
        <view class="mb-[40rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 . , . 
          </text>
        </view>

        <view class="mb-[32rpx]">
          <text class="text-[28rpx] text-[#333333] font-semibold">
 , Daftar
          </text>
        </view>
        <view class="mb-[24rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 3.1 Pengguna: , , . , . 
          </text>
        </view>
        <view class="mb-[24rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 3.2 Daftar: CaptchaPenggunaKata SandiDaftarMasuk. , , Daftar, Perbarui. 
          </text>
        </view>
        <view class="mb-[24rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 3.3 : Kata Sandi, , . , Silakan . 
          </text>
        </view>
        <view class="mb-[24rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 3.4 : , , , . 
          </text>
        </view>
        <view class="mb-[40rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 3.5 : , Konsol Web MrGreat, Proses. , DataHapus, Silakan . 
          </text>
        </view>

        <view class="mb-[32rpx]">
          <text class="text-[28rpx] text-[#333333] font-semibold">
 , 
          </text>
        </view>
        <view class="mb-[24rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 4.1 : , API, KoneksiPerangkat, Deteksi Suara (VAD)(VAD), Pengenalan Suara (ASR)(ASR), (LLM), Sintesis Suara (TTS)(TTS), (VLLM), (Intent), (Memory), Basis Pengetahuan(RAG). 
          </text>
        </view>
        <view class="mb-[24rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 4.2 Agen AI: Konsol Web MrGreatBuatKonfigurasiAgen AI, PeranTemplate, Bahasa, KonfigurasiParameter, , Basis Pengetahuan, Aktifkan, KonfigurasiAgen AI. Agen AI. 
          </text>
        </view>
        <view class="mb-[24rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 4.3 Manajemen Perangkat: Konsol Web MrGreatPerangkat, PerangkatKonfigurasi, Perbarui, OTA. Perangkat. 
          </text>
        </view>
        <view class="mb-[24rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 4.4 : Perangkat, . , . 
          </text>
        </view>
        <view class="mb-[24rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 4.5 : Pengguna, , Perangkat, Cari. 
          </text>
        </view>
        <view class="mb-[24rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 4.6 : Agen AI, , . Konsol Web MrGreatData. 
          </text>
        </view>
        <view class="mb-[24rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 4.7 Basis Pengetahuan: UnggahDokumen, TeksBasis Pengetahuan, Agen AIBasis Pengetahuan. UnggahBasis Pengetahuan, . 
          </text>
        </view>
        <view class="mb-[24rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 4.8 Sidik Suara (Voiceprint): Sidik Suara (Voiceprint), DaftarVerifikasi. DataVerifikasi. 
          </text>
        </view>
        <view class="mb-[24rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 4.9 : , AudioSuara. Suara, . 
          </text>
        </view>
        <view class="mb-[24rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 4.10 MCP: MCP(Model Context Protocol), MCP Server, MCP ClientMCP, . 
          </text>
        </view>
        <view class="mb-[24rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 4.11 : (Context Provider), DataAmbil, , , , Agen AI. 
          </text>
        </view>
        <view class="mb-[24rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 4.12 MQTT: MQTT(Message Queuing Telemetry Transport), PerangkatPesan. MQTTPerangkat, PerangkatStatus. 
          </text>
        </view>
        <view class="mb-[24rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 4.13 : AI, , . , , . , . 
          </text>
        </view>
        <view class="mb-[24rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 4.14 : , Pengguna, , . 
          </text>
        </view>
        <view class="mb-[24rpx] ml-[40rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 AI, : 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[60rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 (1): , AI(glm-4-flash), EdgeTTSSintesis Suara (TTS). 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[60rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 (2): API, OpenAI, , , . , . 
          </text>
        </view>
        <view class="mb-[40rpx] ml-[60rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 (3): AI, FunASRPengenalan Suara (ASR), FishSpeechSintesis Suara (TTS), OllamaLLM. API, . 
          </text>
        </view>
        <view class="mb-[24rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 4.15 : , , . 
          </text>
        </view>

        <view class="mb-[32rpx]">
          <text class="text-[28rpx] text-[#333333] font-semibold">
 , Pengguna
          </text>
        </view>
        <view class="mb-[24rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 5.1 : , , . 
          </text>
        </view>
        <view class="mb-[24rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 5.2 : : 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[40rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 (1), , , , , , . 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[40rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 (2), , , , , . 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[40rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 (3), , , , , . 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[40rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 (4), . 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[40rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 (5), Server, , . 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[40rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 (6), Ambil(). 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[40rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 (7), API. 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[40rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 (8)Agen AI. 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[40rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 (9). 
          </text>
        </view>
        <view class="mb-[40rpx] ml-[40rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 (10), . 
          </text>
        </view>
        <view class="mb-[24rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 5.3 Proses: , Peringatan, , , , . 
          </text>
        </view>

        <view class="mb-[32rpx]">
          <text class="text-[28rpx] text-[#333333] font-semibold">
 , 
          </text>
        </view>
        <view class="mb-[24rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 6.1 : , . . 
          </text>
        </view>
        <view class="mb-[24rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 6.2 : , , , , . 
          </text>
        </view>
        <view class="mb-[24rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 6.3 Pengguna: , Unggah, . , Proses. 
          </text>
        </view>
        <view class="mb-[40rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 6.4 : , . , . 
          </text>
        </view>

        <view class="mb-[32rpx]">
          <text class="text-[28rpx] text-[#333333] font-semibold">
 , 
          </text>
        </view>
        <view class="mb-[24rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 7.1 : , Daftar(, Pengguna), Perangkat, . Silakan . 
          </text>
        </view>
        <view class="mb-[24rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 7.2 : . , , Silakan . 
          </text>
        </view>
        <view class="mb-[40rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 7.3 : Silakan AI, , Kata Sandi, . 
          </text>
        </view>

        <view class="mb-[32rpx]">
          <text class="text-[28rpx] text-[#333333] font-semibold">
 , 
          </text>
        </view>
        <view class="mb-[24rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 8.1 AI: AI, AI, . AI, , . 
          </text>
        </view>
        <view class="mb-[24rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 8.2 : Pengecualian, : 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[40rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 (1), , , . 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[40rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 (2), . 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[40rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 (3)AI. 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[40rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 (4), . 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[40rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 (5), . 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[40rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 (6). 
          </text>
        </view>
        <view class="mb-[40rpx] ml-[40rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 (7). 
          </text>
        </view>
        <view class="mb-[24rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 8.3 : Bahasa, Pengenalan Suara (ASR), Sintesis Suara (TTS), , . . , Silakan . 
          </text>
        </view>
        <view class="mb-[24rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 8.4 : , "". , , . 
          </text>
        </view>
        <view class="mb-[24rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 8.5 : , API(Pengenalan Suara (ASR), LLM, Sintesis Suara (TTS))tidak ditemukan, . Kunci API, , . 
          </text>
        </view>
        <view class="mb-[40rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 8.6 Peringatan: , , Silakan . , Silakan , Kata Sandi, Izin, AktifHTTPS. 
          </text>
        </view>

        <view class="mb-[32rpx]">
          <text class="text-[28rpx] text-[#333333] font-semibold">
 , 
          </text>
        </view>
        <view class="mb-[24rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 9.1 18, . 
          </text>
        </view>
        <view class="mb-[24rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 9.2 , , . 
          </text>
        </view>
        <view class="mb-[40rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 9.3 , Unggah. 
          </text>
        </view>

        <view class="mb-[32rpx]">
          <text class="text-[28rpx] text-[#333333] font-semibold">
 , 
          </text>
        </view>
        <view class="mb-[24rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 10.1 Pengguna: Hentikan. 
          </text>
        </view>
        <view class="mb-[24rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 10.2 : , : 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[40rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 (1). 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[40rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 (2). 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[40rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 (3). 
          </text>
        </view>
        <view class="mb-[40rpx] ml-[40rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 (4)Hentikan. 
          </text>
        </view>
        <view class="mb-[24rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 10.3 Proses: , Data. . 
          </text>
        </view>

        <view class="mb-[32rpx]">
          <text class="text-[28rpx] text-[#333333] font-semibold">
 , 
          </text>
        </view>
        <view class="mb-[24rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 11.1 , , , , . 
          </text>
        </view>
        <view class="mb-[24rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 11.2 , ; , . 
          </text>
        </view>
        <view class="mb-[40rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 11.3 tidak valid, . 
          </text>
        </view>

        <view class="mb-[32rpx]">
          <text class="text-[28rpx] text-[#333333] font-semibold">
 , 
          </text>
        </view>
        <view class="mb-[24rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 12.1 . 
          </text>
        </view>
        <view class="mb-[40rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 12.2 , . 
          </text>
        </view>
      </view>
    </scroll-view>
  </view>
</template>

<style lang="scss" scoped>
</style>
