/// <reference types="vite/client" />
/// <reference types="vite-svg-loader" />

declare module '*.vue' {
  import type { DefineComponent } from 'vue'

  const component: DefineComponent<{}, {}, any>
  export default component
}

interface ImportMetaEnv {
 /** , Nama */
  readonly VITE_APP_TITLE: string
 /** Port */
  readonly VITE_SERVER_PORT: string
 /** Alamat */
  readonly VITE_SERVER_BASEURL: string
 /** H5 */
  readonly VITE_APP_PROXY: 'true' | 'false'
 /** H5, */
 readonly VITE_APP_PROXY_PREFIX: string // /api
 /** UnggahAlamat */
  readonly VITE_UPLOAD_BASEURL: string
 /** console */
  readonly VITE_DELETE_CONSOLE: string
 // ...
}

interface ImportMeta {
  readonly env: ImportMetaEnv
}

declare const __VITE_APP_PROXY__: 'true' | 'false'
declare const __UNI_PLATFORM__: 'app' | 'h5' | 'mp-alipay' | 'mp-baidu' | 'mp-kuaishou' | 'mp-lark' | 'mp-qq' | 'mp-tiktok' | 'mp-weixin' | 'mp-xiaochengxu'
