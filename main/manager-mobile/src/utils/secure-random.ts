/**
 * sm-crypto >= 0.5.0 crypto.getRandomValues 
 * (0.5.0 CSPRNG, tidak didukungMuatPengecualian, CVE-2026-73567). 
 *
 * : 
 * 1. CSPRNG API , . 
 * wx → uni → my → tt → swan → ks → qq → jd → lark → xhs; 
 * App CSPRNG, 
 * secure-random-bridge renderjs (registerRandomBridge ). 
 * 2. , , (fail-closed). 
 * 3. sm-crypto Inisialisasi pnpm patch 
 * (patches/sm-crypto@0.5.8.patch), sm2 await
 * ensureSecureRandomReady() . 
 *
 * CSPRNG (/) reject, . 
 */
const CHUNK_SIZE = 64
const CHUNK_COUNT = 8
const LOW_WATER_MARK = 128

// , , GagalBerhasil
const SHIM_MARKER = Symbol('secureRandomShim')

// App , secure-random-bridge Daftar
let bridgeProvider: ((length: number) => Promise<Uint8Array>) | null = null

export function registerRandomBridge(provider: (length: number) => Promise<Uint8Array>) {
  bridgeProvider = provider
}

/** Daftar, Daftar */
export function unregisterRandomBridge(provider: (length: number) => Promise<Uint8Array>) {
  if (bridgeProvider === provider)
    bridgeProvider = null
}

let pool: number[] = []
let readyPromise: Promise<void> | null = null
let refillInFlight = false

function getGlobalObj(): Record<string, any> | null {
 // sm-crypto globalThis.crypto, 
  if (typeof globalThis !== 'undefined')
    return globalThis as unknown as Record<string, any>
  return null
}

function hasNativeGetRandomValues(): boolean {
  try {
 // globalThis.crypto: Node, h5:ssr CSPRNG window
    const fn = getGlobalObj()?.crypto?.getRandomValues
 // , GagalBerhasil
    return typeof fn === 'function' && !(fn as any)[SHIM_MARKER]
  }
  catch {
    return false
  }
}

/**
 * CSPRNG . 
 * uni.getRandomValues , wx ; 
 * TS Tipe, globalThis , 
 * API . 
 */
function findRandomApi(): { name: string, api: any } | null {
  const globalObj = getGlobalObj()
  const candidates: Array<[string, any]> = [
    ['wx', typeof wx !== 'undefined' ? wx : null],
    ['uni', typeof uni !== 'undefined' ? uni : null],
    ['my', globalObj ? globalObj.my : null],
    ['tt', globalObj ? globalObj.tt : null],
    ['swan', globalObj ? globalObj.swan : null],
    ['ks', globalObj ? globalObj.ks : null],
    ['qq', globalObj ? globalObj.qq : null],
    ['jd', globalObj ? globalObj.jd : null],
    ['lark', globalObj ? globalObj.lark : null],
    ['xhs', globalObj ? globalObj.xhs : null],
  ]
  for (const [name, api] of candidates) {
    if (api && typeof api.getRandomValues === 'function')
      return { name, api }
  }
  return null
}

function fetchRandomChunk(length: number): Promise<Uint8Array> {
  return new Promise((resolve, reject) => {
    const found = findRandomApi()
    if (!found && !bridgeProvider) {
      reject(new Error(
 'tidak didukungAmbilKata Sandi(getRandomValues), SM2 . '
 + ': (wx.getRandomValues), , Node , '
 + 'App (renderjs , secure-random-bridge ); '
 + ' CSPRNG API fail-closed , '
 + 'Silakan secure-random.ts findRandomApi . ',
      ))
      return
    }
    if (found) {
 // API Pengecualian success/fail , Habis waktu readyPromise 
      const timer = setTimeout(() => {
 reject(new Error(`${found.name}.getRandomValues Habis waktu(5s Respons)`))
      }, 5000)
      found.api.getRandomValues({
        length,
        success: (res: { randomValues: ArrayBuffer | Uint8Array | number[] }) => {
          clearTimeout(timer)
          resolve(new Uint8Array(res.randomValues))
        },
        fail: (err: unknown) => {
          clearTimeout(timer)
 reject(err instanceof Error ? err : new Error(`getRandomValues Gagal: ${JSON.stringify(err)}`))
        },
      })
      return
    }
    bridgeProvider!(length).then(resolve, (err: unknown) => {
 reject(err instanceof Error ? err : new Error(`renderjs Gagal: ${String(err)}`))
    })
  })
}

async function refillPool(totalLength: number): Promise<void> {
  const chunks = await Promise.all(
    Array.from({ length: Math.ceil(totalLength / CHUNK_SIZE) }, () => fetchRandomChunk(CHUNK_SIZE)),
  )
  for (const chunk of chunks) {
    for (let i = 0; i < chunk.length; i++)
      pool.push(chunk[i])
  }
}

function scheduleRefill() {
  if (refillInFlight)
    return
  refillInFlight = true
  refillPool(256)
    .catch((err) => {
 // Gagal: , getRandomValues 
 console.warn('[secure-random] Gagal', err)
    })
    .finally(() => {
      refillInFlight = false
    })
}

function createGetRandomValues<T extends ArrayBufferView>(array: T): T {
 // , Uint16Array/Uint32Array 
  const view = array as unknown as ArrayBufferView
  const bytes = new Uint8Array(view.buffer, view.byteOffset, view.byteLength)
  if (pool.length < bytes.length) {
    scheduleRefill()
 throw new Error(', Silakan ensureSecureRandomReady() ')
  }
  for (let i = 0; i < bytes.length; i++)
    bytes[i] = pool[i]
  pool = pool.slice(bytes.length)
  if (pool.length < LOW_WATER_MARK)
    scheduleRefill()
  return array
}

;(createGetRandomValues as any)[SHIM_MARKER] = true

function installShim() {
  const globalObj = getGlobalObj()
  if (!globalObj)
 throw new Error('Ambil, crypto.getRandomValues ')

  if (globalObj.crypto && typeof globalObj.crypto.getRandomValues === 'function')
    return

  if (globalObj.crypto) {
 // , crypto ; defineProperty Gagal
    Object.defineProperty(globalObj.crypto, 'getRandomValues', {
      value: createGetRandomValues,
      configurable: true,
      writable: true,
    })
  }
  else {
    globalObj.crypto = { getRandomValues: createGetRandomValues }
  }
}

/**
 * Kata Sandi( sm2 await). 
 * ; ; 
 * CSPRNG reject, fail-closed Proses. 
 */
export function ensureSecureRandomReady(): Promise<void> {
  if (hasNativeGetRandomValues())
    return Promise.resolve()
  if (!readyPromise) {
    readyPromise = (async () => {
      installShim()
      await refillPool(CHUNK_SIZE * CHUNK_COUNT)
    })().catch((err) => {
 // Gagal, 
      readyPromise = null
      throw err
    })
  }
  return readyPromise
}
