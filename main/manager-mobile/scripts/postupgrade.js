// # `pnpm upgrade` `uniapp` 
// # , , Hapus
// # 

const { exec } = require('node:child_process')

// 
const dependencies = [
  '@dcloudio/uni-app-harmony',
 // TODO: , Silakan Hapus
  '@dcloudio/uni-mp-alipay',
  '@dcloudio/uni-mp-baidu',
  '@dcloudio/uni-mp-jd',
  '@dcloudio/uni-mp-kuaishou',
  '@dcloudio/uni-mp-lark',
  '@dcloudio/uni-mp-qq',
  '@dcloudio/uni-mp-toutiao',
  '@dcloudio/uni-mp-xhs',
  '@dcloudio/uni-quickapp-webview',
 // i18nTemplate
  'vue-i18n',
]

// exec
exec(`pnpm un ${dependencies.join(' ')}`, (error, stdout, stderr) => {
  if (error) {
 // Kesalahan, Kesalahan
 console.error(`: ${error}`)
    return
  }
 // 
  console.log(`stdout: ${stdout}`)
 // Kesalahan, 
  console.error(`stderr: ${stderr}`)
})
