<route lang="jsonc" type="page">
{
  "layout": "default",
  "style": {
    "navigationStyle": "custom",
 "navigationBarTitleText": ""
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
      :title="t('login.privacyPolicy')"
      safe-area-inset-top
      left-arrow
      :bordered="false"
      @click-left="goBack"
    >
      <template #left>
        <wd-icon name="arrow-left" size="18" />
      </template>
    </wd-navbar>
    <scroll-view scroll-y class="box-border flex-1 px-[20rpx] py-[30rpx]" :scroll-with-animation="true">
      <view class="rounded-[16rpx] bg-white px-[30rpx] py-[40rpx] shadow-[0_4rpx_20rpx_rgba(0,0,0,0.05)]">
        <view class="mb-[40rpx] text-center">
          <text class="text-[36rpx] text-[#1a1a1a] font-bold">
            {{ t('login.privacyPolicy') }}
          </text>
        </view>
        <view class="mb-[40rpx] text-center">
          <text class="text-[24rpx] text-[#666666]">
 Perbarui: 2026310
          </text>
        </view>
        <view class="mb-[32rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 
          </text>
        </view>
        <view class="mb-[24rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 MrGreat Server(""). (""""). , . 
          </text>
        </view>
        <view class="mb-[24rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 Silakan , . , . 
          </text>
        </view>
        <view class="mb-[40rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 Konsol Web MrGreat(), API, , , , , . 
          </text>
        </view>
        <view class="mb-[32rpx]">
          <text class="text-[30rpx] text-[#1a1a1a] font-bold">
 , 
          </text>
        </view>
        <view class="mb-[24rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 , : 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 1.1 Daftar: Daftar, Pengguna, Kata Sandi, BuatVerifikasi. 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 1.2 Perangkat: Perangkat, Perangkat(Perangkat, MACAlamat), Perangkat, , Manajemen Perangkat. 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 1.3 Agen AIKonfigurasi: BuatKonfigurasiAgen AI, PeranTemplate, Bahasa, ParameterKonfigurasi, AI. 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 1.4 Data: , Deteksi Suara (VAD)(VAD)Status, ProsesData, Pengenalan Suara (ASR)(ASR)Bahasa(LLM)Proses, . 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 1.5 Data: , ProsesPerangkatData, , , . 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 1.6 Data: Aktifkan, Agen AI, , . 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 1.7 Basis PengetahuanData: Basis Pengetahuan, UnggahDokumen, TeksBasis Pengetahuan, Agen AI. 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 1.8 Data: Sidik Suara (Voiceprint), , Verifikasi. 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 1.9 Data: Agen AI, Teks, Waktu, , Cari. 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 1.10 AudioData: , Agen AIAudioData, Cari. 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 1.11 Agen AIKonfigurasiData: KonfigurasiAgen AI, , Konfigurasi, , Agen AI. 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 1.12 PerangkatData: OTA, Perangkat, , Manajemen Perangkat. 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 1.13 : , , Waktu, IPAlamat, Tipe, , . 
          </text>
        </view>
        <view class="mb-[40rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 1.14 Captcha: Masuk, KirimCaptcha, Verifikasi. 
          </text>
        </view>
        <view class="mb-[32rpx]">
          <text class="text-[30rpx] text-[#1a1a1a] font-bold">
 , 
          </text>
        </view>
        <view class="mb-[24rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 : 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 (1), , , Manajemen Perangkat, Agen AIKonfigurasi. 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 (2)ProsesPermintaan, Deteksi Suara (VAD)(VAD), AIPengenalan Suara (ASR), , Sintesis Suara (TTS). 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 (3)ProsesData, . 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 (4)Data, . 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 (5)UnggahBasis Pengetahuan, Agen AI. 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 (6), Verifikasi, , . 
          </text>
        </view>
        <view class="mb-[40rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 (7). 
          </text>
        </view>
        <view class="mb-[24rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 . , . 
          </text>
        </view>
        <view class="mb-[32rpx]">
          <text class="text-[30rpx] text-[#1a1a1a] font-bold">
 , 
          </text>
        </view>
        <view class="mb-[24rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 . , : 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 3.1 : , , Data, DataTeksAI(Bahasa, Pengenalan Suara (ASR), Sintesis Suara (TTS), )Proses. , Silakan ProsesData. 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 3.2 : , , . 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 3.3 : , Pengguna, , . 
          </text>
        </view>
        <view class="mb-[40rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 3.4 : , . 
          </text>
        </view>
        <view class="mb-[32rpx]">
          <text class="text-[30rpx] text-[#1a1a1a] font-bold">
 , 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 4.1 : Server, Data(MySQL/PostgreSQL)Cache(Redis). 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 4.2 : . , WaktuHapusProses, . 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 4.3 : , Data, , . Silakan , , . 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 4.4 Proses: , , , , . 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 4.5 : , : 
          </text>
        </view>
        <view class="mb-[8rpx] ml-[40rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 (1): , , DataProses. 
          </text>
        </view>
        <view class="mb-[8rpx] ml-[40rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 (2): , Data. 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 4.6 Data: , AI. 
          </text>
        </view>
        <view class="mb-[32rpx]">
          <text class="text-[30rpx] text-[#1a1a1a] font-bold">
 , 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 5.1 Cari: Konsol Web MrGreat, Perangkat, Agen AIKonfigurasi. 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 5.2 Ubah: , Konsol Web MrGreat, Proses. 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 5.3 Hapus: , PermintaanHapus: (1)Proses, ; (2), ; (3). 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 5.4 : Konsol Web MrGreat, Proses. 
          </text>
        </view>
        <view class="mb-[40rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 5.5 : . 
          </text>
        </view>
        <view class="mb-[32rpx]">
          <text class="text-[30rpx] text-[#1a1a1a] font-bold">
 , 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 6.1 . 18, Silakan . 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 6.2 , Silakan , Hapus. 
          </text>
        </view>
        <view class="mb-[40rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 6.3 , , . 
          </text>
        </view>
        <view class="mb-[32rpx]">
          <text class="text-[30rpx] text-[#1a1a1a] font-bold">
 , 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 7.1 , , : Deteksi Suara (VAD)(VAD), Pengenalan Suara (ASR)(ASR), Model Bahasa (LLM)(LLM), Sintesis Suara (TTS)(TTS), , Captcha, MQTTPesan, Data. 
          </text>
        </view>
        <view class="mb-[40rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 7.2 DataProses. , . 
          </text>
        </view>
        <view class="mb-[32rpx]">
          <text class="text-[30rpx] text-[#1a1a1a] font-bold">
 , Cookie
          </text>
        </view>
        <view class="mb-[16rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 8.1 CookieSimpanMasukStatus, , . 
          </text>
        </view>
        <view class="mb-[40rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 8.2 Cookie. Silakan , NonaktifCookie, . 
          </text>
        </view>
        <view class="mb-[32rpx]">
          <text class="text-[30rpx] text-[#1a1a1a] font-bold">
 , 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 9.1 , . . 
          </text>
        </view>
        <view class="mb-[40rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 9.2 , . 
          </text>
        </view>
        <view class="mb-[32rpx]">
          <text class="text-[30rpx] text-[#1a1a1a] font-bold">
 , 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 10.1 Silakan AI, , , Kata Sandi, , . 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 10.2 Silakan Kata Sandi, . 
          </text>
        </view>
        <view class="mb-[40rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 10.3 , Silakan . 
          </text>
        </view>
        <view class="mb-[32rpx]">
          <text class="text-[30rpx] text-[#1a1a1a] font-bold">
 , 
          </text>
        </view>
        <view class="mb-[16rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 11.1 , , (, ). 
          </text>
        </view>
        <view class="mb-[40rpx] ml-[20rpx]">
          <text class="text-[28rpx] text-[#333333] leading-[1.8]">
 11.2 , , . 
          </text>
        </view>
      </view>
    </scroll-view>
  </view>
</template>
