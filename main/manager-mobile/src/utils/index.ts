import smCrypto from 'sm-crypto'
import { pages, subPackages } from '@/pages.json'

import { isMpWeixin } from './platform'
import { ensureSecureRandomReady } from './secure-random'

/**
 * Ambil sm2 (Kata Sandi). 
 *
 * sm-crypto >= 0.5.0(CVE-2026-73567 ) crypto.getRandomValues. 
 * API, pnpm patch(patches/sm-crypto@0.5.8.patch)
 * sm-crypto Inisialisasi, secure-random.ts 
 * . sm2 await , wx.getRandomValues
 * ; / Node globalThis.crypto . 
 */
async function getSm2(): Promise<typeof smCrypto.sm2> {
  await ensureSecureRandomReady()
  return smCrypto.sm2
}

/**
 * Alamat
 */
export const SERVER_BASE_URL_OVERRIDE_KEY = 'server_base_url_override'

/**
 * //Ambil Alamat
 */
export function setServerBaseUrlOverride(url: string) {
  uni.setStorageSync(SERVER_BASE_URL_OVERRIDE_KEY, url)
}

export function clearServerBaseUrlOverride() {
  uni.removeStorageSync(SERVER_BASE_URL_OVERRIDE_KEY)
}

export function getServerBaseUrlOverride(): string | null {
  const value = uni.getStorageSync(SERVER_BASE_URL_OVERRIDE_KEY)
  return value || null
}

export function getLastPage() {
 // getCurrentPages() 1, 
  // const lastPage = getCurrentPages().at(-1)
 // , [ src/interceptions/prototype.ts, ]
  const pages = getCurrentPages()
  return pages[pages.length - 1]
}

/**
 * Ambil path Path redirectPath Path
 * path '/pages/login/index'
 * redirectPath '/pages/demo/base/route-interceptor'
 */
export function currRoute() {
  const lastPage = getLastPage()
  const currRoute = (lastPage as any).$page
  // console.log('lastPage.$page:', currRoute)
  // console.log('lastPage.$page.fullpath:', currRoute.fullPath)
  // console.log('lastPage.$page.options:', currRoute.options)
  // console.log('lastPage.options:', (lastPage as any).options)
 // , fullPath , 
  const { fullPath } = currRoute as { fullPath: string }
  // console.log(fullPath)
 // eg: /pages/login/index?redirect=%2Fpages%2Fdemo%2Fbase%2Froute-interceptor ()
  // eg: /pages/login/index?redirect=%2Fpages%2Froute-interceptor%2Findex%3Fname%3Dfeige%26age%3D30(h5)
  return getUrlObj(fullPath)
}

function ensureDecodeURIComponent(url: string) {
  if (url.startsWith('%')) {
    return ensureDecodeURIComponent(decodeURIComponent(url))
  }
  return url
}
/**
 * Urai url path query
 * url: /pages/login/index?redirect=%2Fpages%2Fdemo%2Fbase%2Froute-interceptor
 * : {path: /pages/login/index, query: {redirect: /pages/demo/base/route-interceptor}}
 */
export function getUrlObj(url: string) {
  const [path, queryStr] = url.split('?')
  // console.log(path, queryStr)

  if (!queryStr) {
    return {
      path,
      query: {},
    }
  }
  const query: Record<string, string> = {}
  queryStr.split('&').forEach((item) => {
    const [key, value] = item.split('=')
    // console.log(key, value)
 query[key] = ensureDecodeURIComponent(value) // decodeURIComponent , h5y
  })
  return { path, query }
}
/**
 * Masuk pages, 
 * , key , Default needLogin, route-block 
 * key, pages, key, key 
 */
export function getAllPages(key = 'needLogin') {
 // Proses
  const mainPages = pages
    .filter(page => !key || page[key])
    .map(page => ({
      ...page,
      path: `/${page.path}`,
    }))

 // Proses
  const subPages: any[] = []
  subPackages.forEach((subPageObj) => {
    // console.log(subPageObj)
    const { root } = subPageObj

    subPageObj.pages
      .filter(page => !key || page[key])
      .forEach((page: { path: string } & Record<string, any>) => {
        subPages.push({
          ...page,
          path: `/${root}/${page.path}`,
        })
      })
  })
  const result = [...mainPages, ...subPages]
  // console.log(`getAllPages by ${key} result: `, result)
  return result
}

/**
 * Masuk pages, 
 * path 
 */
export const getNeedLoginPages = (): string[] => getAllPages('needLogin').map(page => page.path)

/**
 * Masuk pages, 
 * path 
 */
export const needLoginPages: string[] = getAllPages('needLogin').map(page => page.path)

/**
 * , Ambil baseUrl
 */
export function getEnvBaseUrl() {
 // PenggunaAlamat, 
  const override = getServerBaseUrlOverride()
  if (override)
    return override

 // PermintaanAlamat(Default env)
  let baseUrl = import.meta.env.VITE_SERVER_BASEURL

 // # develop, trial, release UnggahAlamat, . 
  const VITE_SERVER_BASEURL__WEIXIN_DEVELOP = 'https://ukw0y1.laf.run'
  const VITE_SERVER_BASEURL__WEIXIN_TRIAL = 'https://ukw0y1.laf.run'
  const VITE_SERVER_BASEURL__WEIXIN_RELEASE = 'https://ukw0y1.laf.run'

 // 
  if (isMpWeixin) {
    const {
      miniProgram: { envVersion },
    } = uni.getAccountInfoSync()

    switch (envVersion) {
      case 'develop':
        baseUrl = VITE_SERVER_BASEURL__WEIXIN_DEVELOP || baseUrl
        break
      case 'trial':
        baseUrl = VITE_SERVER_BASEURL__WEIXIN_TRIAL || baseUrl
        break
      case 'release':
        baseUrl = VITE_SERVER_BASEURL__WEIXIN_RELEASE || baseUrl
        break
    }
  }

  return baseUrl
}

/**
 * , Ambil UPLOAD_BASEURL
 */
export function getEnvBaseUploadUrl() {
 // PermintaanAlamat
  let baseUploadUrl = import.meta.env.VITE_UPLOAD_BASEURL

  const VITE_UPLOAD_BASEURL__WEIXIN_DEVELOP = 'https://ukw0y1.laf.run/upload'
  const VITE_UPLOAD_BASEURL__WEIXIN_TRIAL = 'https://ukw0y1.laf.run/upload'
  const VITE_UPLOAD_BASEURL__WEIXIN_RELEASE = 'https://ukw0y1.laf.run/upload'

 // 
  if (isMpWeixin) {
    const {
      miniProgram: { envVersion },
    } = uni.getAccountInfoSync()

    switch (envVersion) {
      case 'develop':
        baseUploadUrl = VITE_UPLOAD_BASEURL__WEIXIN_DEVELOP || baseUploadUrl
        break
      case 'trial':
        baseUploadUrl = VITE_UPLOAD_BASEURL__WEIXIN_TRIAL || baseUploadUrl
        break
      case 'release':
        baseUploadUrl = VITE_UPLOAD_BASEURL__WEIXIN_RELEASE || baseUploadUrl
        break
    }
  }

  return baseUploadUrl
}

/**
 * SM2Kunci API(Format)
 * @returns {Promise<object>} 
 */
export async function generateSm2KeyPairHex() {
 // sm-cryptoSM2Kunci API
  const sm2 = await getSm2()
  const keypair = sm2.generateKeyPairHex()

  return {
    publicKey: keypair.publicKey,
    privateKey: keypair.privateKey,
 clientPublicKey: keypair.publicKey, // Klien
 clientPrivateKey: keypair.privateKey, // Klien
  }
}

/**
 * SM2
 * @param {string} publicKey (Format)
 * @param {string} plainText 
 * @returns {Promise<string>} (Format)
 */
export async function sm2Encrypt(publicKey: string, plainText: string): Promise<string> {
  if (!publicKey) {
 throw new Error('nullundefined')
  }

  if (!plainText) {
 throw new Error('tidak boleh kosong')
  }

  const sm2 = await getSm2()
 // SM2, 04
  const encrypted = sm2.doEncrypt(plainText, publicKey, 1)
 // Format(, 04)
  const result = `04${encrypted}`

  return result
}

/**
 * SM2
 * @param {string} privateKey (Format)
 * @param {string} cipherText (Format)
 * @returns {Promise<string>} (, )
 */
export async function sm2Decrypt(privateKey: string, cipherText: string): Promise<string> {
  const sm2 = await getSm2()
 // 04()
  const dataWithoutPrefix = cipherText.startsWith('04') ? cipherText.substring(2) : cipherText
 // SM2
  return sm2.doDecrypt(dataWithoutPrefix, privateKey, 1)
}

type AnyFunction = (...args: any[]) => any

interface DebouncedFunction extends AnyFunction {
  cancel: () => void
}

/**
 * 
 * @param fn 
 * @param delay Waktu(), Default500ms
 * @param immediate , Defaultfalse
 * @returns Proses
 */
export function debounce<T extends AnyFunction>(
  fn: T,
  delay = 500,
  immediate = false,
): DebouncedFunction {
  let timer: ReturnType<typeof setTimeout> | null = null

  const debounced = function (this: any, ...args: Parameters<T>) {
    if (timer) {
      clearTimeout(timer)
    }

    if (immediate && !timer) {
      fn.apply(this, args)
    }

    timer = setTimeout(() => {
      if (!immediate) {
        fn.apply(this, args)
      }
      timer = null
    }, delay)
  } as DebouncedFunction

  debounced.cancel = () => {
    if (timer) {
      clearTimeout(timer)
      timer = null
    }
  }

  return debounced
}

type DeepCloneTarget = string | number | boolean | null | undefined | object

/**
 * 
 * @param target 
 * @returns 
 */
export function deepClone<T extends DeepCloneTarget>(target: T): T {
  if (target === null || typeof target !== 'object') {
    return target
  }

  if (target instanceof Date) {
    return new Date(target.getTime()) as any
  }

  if (Array.isArray(target)) {
    return target.map(item => deepClone(item)) as any
  }

  if (target instanceof Object) {
    const clonedObj = {} as T
    for (const key in target) {
      if (Object.prototype.hasOwnProperty.call(target, key)) {
        (clonedObj as any)[key] = deepClone((target as any)[key])
      }
    }
    return clonedObj
  }

  return target
}
