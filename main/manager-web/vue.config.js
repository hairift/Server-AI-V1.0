const { defineConfig } = require('@vue/cli-service');
const dotenv = require('dotenv');
// TerserPlugin JavaScript
const TerserPlugin = require('terser-webpack-plugin');
// CompressionPlugin Aktifkan Gzip 
const CompressionPlugin = require('compression-webpack-plugin')
// BundleAnalyzerPlugin Berkas
const BundleAnalyzerPlugin = require('webpack-bundle-analyzer').BundleAnalyzerPlugin;
// WorkboxPlugin Service Worker
const { InjectManifest } = require('workbox-webpack-plugin');
// path 

const path = require('path')

function resolve(dir) {
  return path.join(__dirname, dir)
}

// Muat .env Berkas
dotenv.config();

// CDNDaftar, Service Worker
const cdnResources = {
  css: [
    'https://unpkg.com/element-ui@2.15.14/lib/theme-chalk/index.css',
    'https://cdnjs.cloudflare.com/ajax/libs/normalize/8.0.1/normalize.min.css'
  ],
  js: [
    'https://unpkg.com/vue@2.6.14/dist/vue.min.js',
    'https://unpkg.com/vue-router@3.6.5/dist/vue-router.min.js',
    'https://unpkg.com/vuex@3.6.2/dist/vuex.min.js',
    'https://unpkg.com/element-ui@2.15.14/lib/index.js',
    'https://unpkg.com/axios@0.27.2/dist/axios.min.js',
    'https://unpkg.com/opus-decoder@0.7.7/dist/opus-decoder.min.js'
  ]
};

// CDN
const useCDN = process.env.VUE_APP_USE_CDN === 'true';

module.exports = defineConfig({
 productionSourceMap: process.env.NODE_ENV !== 'production', // source map
  devServer: {
 port: 8001, // Port 8001
    proxy: {
      '/mrgreat': {
        target: 'http://127.0.0.1:8002',
        changeOrigin: true
      }
    },
    client: {
 overlay: false, // webpack Kesalahan
    },
  },
  publicPath: process.env.VUE_APP_PUBLIC_PATH || "/",
  chainWebpack: config => {

 // Ubah HTML Konfigurasi, CDN 
    config.plugin('html')
      .tap(args => {
 // KonfigurasiCDN
        if (process.env.NODE_ENV === 'production' && useCDN) {
          args[0].cdn = cdnResources;
        }
        return args;
      });

 // 
    config.optimization.splitChunks({
      chunks: 'all',
      minSize: 20000,
      maxSize: 250000,
      cacheGroups: {
        vendors: {
          name: 'chunk-vendors',
          test: /[\\/]node_modules[\\/]/,
          priority: -10,
          chunks: 'initial',
        },
        common: {
          name: 'chunk-common',
          minChunks: 2,
          priority: -20,
          chunks: 'initial',
          reuseExistingChunk: true,
        },
      }
    });

 // Aktif
    config.optimization.usedExports(true);
    config.optimization.concatenateModules(true);
    config.optimization.minimize(true);
  },
  configureWebpack: config => {
    if (process.env.NODE_ENV === 'production') {
 // AktifkanThread
      config.optimization = {
        minimize: true,
        minimizer: [
          new TerserPlugin({
            parallel: true,
            terserOptions: {
              compress: {
                drop_console: true,
                drop_debugger: true,
                pure_funcs: ['console.log']
              }
            }
          })
        ]
      };
      config.plugins.push(
        new CompressionPlugin({
          algorithm: 'gzip',
          test: /\.(js|css|html|svg)$/,
          threshold: 20480,
          minRatio: 0.8
        })
      );

 // CDNService Worker
      config.plugins.push(
        new InjectManifest({
          swSrc: path.resolve(__dirname, 'src/service-worker.js'),
          swDest: 'service-worker.js',
          exclude: [/\.map$/, /asset-manifest\.json$/],
          maximumFileSizeToCacheInBytes: 5 * 1024 * 1024, // 5MB
 // Service Worker
          injectionPoint: 'self.__WB_MANIFEST',
 // Service Worker
          additionalManifestEntries: useCDN ?
            [{ url: 'cdn-mode', revision: 'enabled' }] :
            [{ url: 'cdn-mode', revision: 'disabled' }]
        })
      );

 // CDN, Konfigurasiexternals
      if (useCDN) {
        config.externals = {
          'vue': 'Vue',
          'vue-router': 'VueRouter',
          'vuex': 'Vuex',
          'element-ui': 'ELEMENT',
          'axios': 'axios',
          'opus-decoder': 'OpusDecoder'
        };
      } else {
 // CDNexternals, webpack
        config.externals = {};
      }

 if (process.env.ANALYZE === 'true') { // 
        config.plugins.push(
          new BundleAnalyzerPlugin({
 analyzerMode: 'server', // AktifkanServer
 openAnalyzer: true, // 
 analyzerPort: 8888 // Port
          })
        );
      }
      config.cache = {
 type: 'filesystem', // BerkasCache
 cacheDirectory: path.resolve(__dirname, '.webpack_cache'), // CacheDirektori
 allowCollectingMemory: true, // Aktif
 compression: 'gzip', // AktifgzipCache
 maxAge: 5184000000, // Cache 1
        buildDependencies: {
 config: [__filename] // File KonfigurasiUbahCache
        }
      };
    }
  },
 // CDNservice-worker.js
  pwa: {
    workboxOptions: {
      skipWaiting: true,
      clientsClaim: true
    }
  }
});
