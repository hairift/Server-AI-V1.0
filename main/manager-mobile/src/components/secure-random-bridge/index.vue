<script lang="ts">
import { defineComponent } from 'vue'
// #ifdef APP-PLUS
import { ensureSecureRandomReady, registerRandomBridge, unregisterRandomBridge } from '@/utils/secure-random'
// #endif

interface BridgeItem {
  length: number
  resolve: (bytes: number[]) => void
  reject: (err: Error) => void
}

/**
 * App ( #ifdef APP-PLUS ): 
 * Web Crypto, renderjs WebView 
 * crypto.getRandomValues callMethod , Daftar secure-random . 
 */
export default defineComponent({
  data() {
    return {
 /** renderjs ( prop ) */
      bridgeRequest: null as { id: number, length: number } | null,
 // Tipe: renderjs uni-app Proses, 
      secureRandomRenderer: { onPropChange: () => {} } as { onPropChange: (...args: any[]) => void },
      seq: 0,
      queue: [] as BridgeItem[],
      sending: false,
      currentId: 0,
      timeoutTimer: undefined as ReturnType<typeof setTimeout> | undefined,
      provider: undefined as ((length: number) => Promise<Uint8Array>) | undefined,
    }
  },
  mounted() {
    // #ifdef APP-PLUS
    this.provider = (length: number) =>
      this.requestBytes(length).then(bytes => new Uint8Array(bytes))
    registerRandomBridge(this.provider)
    ensureSecureRandomReady().catch((e: Error) => {
 console.warn('[secure-random] App Gagal', e)
    })
    // #endif
  },
  beforeUnmount() {
    // #ifdef APP-PLUS
 // Antrean, pending Promise settle, readyPromise 
    if (this.provider)
      unregisterRandomBridge(this.provider)
    for (const item of this.queue)
 item.reject(new Error('secure-random-bridge , Permintaan'))
    this.queue = []
    this.sending = false
    // #endif
    clearTimeout(this.timeoutTimer)
  },
  methods: {
    requestBytes(length: number): Promise<number[]> {
      return new Promise((resolve, reject) => {
        this.queue.push({ length, resolve, reject })
        this.pump()
      })
    },
 /** Kirim: prop Status, Permintaan */
    pump() {
      if (this.sending || this.queue.length === 0)
        return
      this.sending = true
      const item = this.queue[0]
      this.currentId = ++this.seq
      this.bridgeRequest = { id: this.currentId, length: item.length }
 // Habis waktu: Respons fail-closed , Masuk
      clearTimeout(this.timeoutTimer)
      this.timeoutTimer = setTimeout(() => {
 this.onRandomResult({ id: this.currentId, error: 'renderjs Permintaan habis waktu' })
      }, 5000)
    },
 /** renderjs callMethod Hasil(Kesalahan) */
    onRandomResult(res: { id: number, bytes?: number[], error?: string }) {
      if (res.id !== this.currentId)
        return
      clearTimeout(this.timeoutTimer)
      const item = this.queue.shift()
      this.sending = false
      if (item) {
        if (res.error)
          item.reject(new Error(res.error))
        else
          item.resolve(res.bytes || [])
      }
      this.pump()
    },
  },
})
</script>

<script module="secureRandomRenderer" lang="renderjs">
// (WebView): crypto.getRandomValues
export default {
  methods: {
    onPropChange(newVal, oldVal, ownerInstance, instance) {
      if (!newVal || !newVal.id || !newVal.length)
        return
      try {
        const cryptoObj = (typeof crypto !== 'undefined' && crypto)
          || (typeof window !== 'undefined' && window.crypto)
        if (!cryptoObj || typeof cryptoObj.getRandomValues !== 'function')
 throw new Error(' crypto.getRandomValues')
        const bytes = new Uint8Array(newVal.length)
        cryptoObj.getRandomValues(bytes)
        ownerInstance.callMethod('onRandomResult', { id: newVal.id, bytes: Array.from(bytes) })
      }
      catch (e) {
        ownerInstance.callMethod('onRandomResult', {
          id: newVal.id,
          error: String((e && e.message) || e),
        })
      }
    },
  },
}
</script>

<template>
  <view
    class="secure-random-bridge"
    :prop="bridgeRequest"
    :change:prop="secureRandomRenderer.onPropChange"
  />
</template>

<style>
.secure-random-bridge {
  width: 0;
  height: 0;
  overflow: hidden;
}
</style>
