import path from 'node:path'
import process from 'node:process'
import Uni from '@dcloudio/vite-plugin-uni'
import Components from '@uni-helper/vite-plugin-uni-components'
// @see https://uni-helper.js.org/vite-plugin-uni-layouts
import UniLayouts from '@uni-helper/vite-plugin-uni-layouts'
// @see https://github.com/uni-helper/vite-plugin-uni-manifest
import UniManifest from '@uni-helper/vite-plugin-uni-manifest'
// @see https://uni-helper.js.org/vite-plugin-uni-pages
import UniPages from '@uni-helper/vite-plugin-uni-pages'
// @see https://github.com/uni-helper/vite-plugin-uni-platform
// @uni-helper/vite-plugin-uni-pages 
import UniPlatform from '@uni-helper/vite-plugin-uni-platform'
/**
 * , , 
 * @see https://github.com/uni-ku/bundle-optimizer
 */
import Optimization from '@uni-ku/bundle-optimizer'
import dayjs from 'dayjs'
import { visualizer } from 'rollup-plugin-visualizer'
import AutoImport from 'unplugin-auto-import/vite'
import { defineConfig, loadEnv } from 'vite'
import ViteRestart from 'vite-plugin-restart'

// https://vitejs.dev/config/
export default async ({ command, mode }) => {
  // @see https://unocss.dev/
  const UnoCSS = (await import('unocss/vite')).default
  // console.log(mode === process.env.NODE_ENV) // true

 // mode: 
  console.log('command, mode -> ', command, mode)
 // pnpm dev:h5 => serve development
 // pnpm build:h5 => build production
 // pnpm dev:mp-weixin => build development (, commandbuild)
 // pnpm build:mp-weixin => build production
 // pnpm dev:app => build development (, commandbuild)
 // pnpm build:app => build production
 // dev build .env.development .env.production 

  const { UNI_PLATFORM } = process.env
 console.log('UNI_PLATFORM -> ', UNI_PLATFORM) // mp-weixin, h5, app 

  const env = loadEnv(mode, path.resolve(process.cwd(), 'env'))
  const {
    VITE_APP_PORT,
    VITE_SERVER_BASEURL,
    VITE_DELETE_CONSOLE,
    VITE_SHOW_SOURCEMAP,
    VITE_APP_PUBLIC_BASE,
    VITE_APP_PROXY,
    VITE_APP_PROXY_PREFIX,
  } = env
 console.log(' env -> ', env)

  return defineConfig({
 envDir: './env', // envDirektori
    base: VITE_APP_PUBLIC_BASE,
    plugins: [
      UniPages({
        exclude: ['**/components/**/**.*'],
 // homePage vue Berkas route-block type="home"
 // pages Direktori src/pages, DirektoriKonfigurasipagesDirektori
 subPackages: ['src/pages-sub'], // , Konfigurasi, pagesDirektori
        dts: 'src/types/uni-pages.d.ts',
      }),
      UniLayouts(),
      UniPlatform(),
      UniManifest(),
 // UniXXX Uni 
      {
 // dcloudio @dcloudio/uni-mp-compiler BUG
 // github issue: https://github.com/dcloudio/uni-app/issues/4952
 // Nonaktif vite:vue devToolsEnabled, vue Template inline true
        name: 'fix-vite-plugin-vue',
        configResolved(config) {
          const plugin = config.plugins.find(p => p.name === 'vite:vue')
          if (plugin && plugin.api && plugin.api.options) {
            plugin.api.options.devToolsEnabled = false
          }
        },
      },
      UnoCSS(),
      AutoImport({
        imports: ['vue', 'uni-app'],
        dts: 'src/types/auto-import.d.ts',
 dirs: ['src/hooks'], // hooks
        vueTemplate: true, // default false
      }),
 // Optimization page.json Berkas, UniPages 
      Optimization({
        enable: {
          'optimization': true,
          'async-import': true,
          'async-component': true,
        },
        dts: {
          base: 'src/types',
        },
        logger: false,
      }),

      ViteRestart({
 // , Ubahvite.config.jsBerkasKonfigurasi
        restart: ['vite.config.js'],
      }),
 // h5 BUILD_TIME BUILD_BRANCH
      UNI_PLATFORM === 'h5' && {
        name: 'html-transform',
        transformIndexHtml(html) {
          return html.replace('%BUILD_TIME%', dayjs().format('YYYY-MM-DD HH:mm:ss'))
        },
      },
 // , h5 + 
      UNI_PLATFORM === 'h5'
      && mode === 'production'
      && visualizer({
        filename: './node_modules/.cache/visualizer/stats.html',
        open: false,
        gzipSize: true,
        brotliSize: true,
      }),
 // app Aktif copyNativeRes 
      // UNI_PLATFORM === 'app' && copyNativeRes(),
      Components({
        extensions: ['vue'],
 deep: true, // Direktori, 
 directoryAsNamespace: false, // Direktori, true Direktori+, 
 dts: 'src/types/components.d.ts', // TipeBerkasPath( TypeScript )
      }),
      Uni(),
    ],
    define: {
      __UNI_PLATFORM__: JSON.stringify(UNI_PLATFORM),
      __VITE_APP_PROXY__: JSON.stringify(VITE_APP_PROXY),
    },
    css: {
      postcss: {
        plugins: [
          // autoprefixer({
 // // 
          //   overrideBrowserslist: ['> 1%', 'last 2 versions'],
          // }),
        ],
      },
    },

    resolve: {
      alias: {
        '@': path.join(process.cwd(), './src'),
        '@img': path.join(process.cwd(), './src/static/images'),
      },
    },
    server: {
      host: '0.0.0.0',
      hmr: true,
      port: Number.parseInt(VITE_APP_PORT, 10),
 // H5 , (build, devServer)
      proxy: JSON.parse(VITE_APP_PROXY)
        ? {
            [VITE_APP_PROXY_PREFIX]: {
              target: VITE_SERVER_BASEURL,
              changeOrigin: true,
              rewrite: path => path.replace(new RegExp(`^${VITE_APP_PROXY_PREFIX}`), ''),
            },
          }
        : undefined,
    },
    esbuild: {
      drop: VITE_DELETE_CONSOLE === 'true' ? ['console', 'debugger'] : ['debugger'],
    },
    build: {
      sourcemap: false,
 // h5
 // sourcemap: VITE_SHOW_SOURCEMAP === 'true', // Defaultfalse
      target: 'es6',
 // 
      minify: mode === 'development' ? false : 'esbuild',

    },
  })
}
