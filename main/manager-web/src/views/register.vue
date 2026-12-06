<template>
  <div class="auth-page">
    <header class="auth-topbar">
      <div class="auth-brand">
        <img src="@/assets/mrgreat-mascot.png" alt="Maskot MrGreat" class="auth-mascot-sm" />
        <span class="auth-brand-name">MrGreat Server</span>
      </div>
      <div class="auth-lang-toggle" role="group" aria-label="Pilihan Bahasa">
        <button type="button" class="lang-pill" :class="{ active: currentLanguage === 'id' }" @click="switchLang('id')">ID</button>
        <button type="button" class="lang-pill" :class="{ active: currentLanguage === 'en' }" @click="switchLang('en')">EN</button>
      </div>
    </header>

    <main class="auth-main">
      <section class="auth-showcase" aria-label="Identitas MrGreat Server">
        <div class="showcase-inner">
          <img src="@/assets/ucic-logo.png" alt="Logo Universitas Catur Insan Cendekia" class="showcase-ucic-logo" />
          <div class="showcase-mascot-wrap">
            <img src="@/assets/mrgreat-mascot.png" alt="Maskot MrGreat UCIC" class="showcase-mascot" />
          </div>
          <h1 class="showcase-title">MrGreat AI Server</h1>
          <p class="showcase-desc">
            {{ currentLanguage === 'en'
              ? 'Create an account to configure ESP32 voice agents, Indonesian TTS voices, and UCIC Campus RAG.'
              : 'Daftarkan akun untuk mengelola perangkat ESP32, suara TTS Bahasa Indonesia, dan basis pengetahuan kampus UCIC.' }}
          </p>
          <div class="showcase-owner">
            <img src="@/assets/owner-arif-triyana.png" alt="Muhammad Arif Triyana" class="owner-avatar" />
            <div class="owner-meta">
              <span class="owner-name">Muhammad Arif Triyana</span>
              <span class="owner-role">Teknik Informatika · Universitas Catur Insan Cendekia</span>
            </div>
          </div>
        </div>
      </section>

      <section class="auth-card-wrap">
        <form class="auth-card" @submit.prevent="register" novalidate>
          <div class="auth-card-head">
            <h2 class="auth-title">{{ $t('register.title') }}</h2>
            <p class="auth-subtitle">{{ $t('register.welcome') }}</p>
          </div>

          <div class="auth-fields">
            <div class="field-group" v-if="!enableMobileRegister">
              <label for="reg-username" class="field-label">{{ currentLanguage === 'en' ? 'Username' : 'Nama Pengguna' }}</label>
              <el-input id="reg-username" v-model="form.username" :placeholder="$t('register.usernamePlaceholder')" />
            </div>

            <template v-if="enableMobileRegister">
              <div class="field-group">
                <label for="reg-mobile" class="field-label">{{ currentLanguage === 'en' ? 'Mobile Number' : 'Nomor Ponsel' }}</label>
                <div class="mobile-input-row">
                  <el-select v-model="form.areaCode" class="area-select" filterable>
                    <el-option v-for="item in mobileAreaList" :key="item.key" :label="`${item.name} (${item.key})`" :value="item.key" />
                  </el-select>
                  <el-input id="reg-mobile" v-model="form.mobile" :placeholder="$t('register.mobilePlaceholder')" />
                </div>
              </div>
              <div class="field-group">
                <label for="reg-captcha-m" class="field-label">Captcha</label>
                <div class="captcha-row">
                  <el-input id="reg-captcha-m" v-model="form.captcha" :placeholder="$t('register.captchaPlaceholder')" />
                  <button type="button" class="captcha-btn" @click="fetchCaptcha" aria-label="Segarkan captcha">
                    <img v-if="captchaUrl" :src="captchaUrl" alt="Kode Captcha" class="captcha-img" />
                    <span v-else class="captcha-fallback">Muat Ulang</span>
                  </button>
                </div>
              </div>
              <div class="field-group">
                <label for="reg-sms" class="field-label">{{ currentLanguage === 'en' ? 'Verification Code' : 'Kode Verifikasi SMS' }}</label>
                <div class="captcha-row">
                  <el-input id="reg-sms" v-model="form.mobileCaptcha" :placeholder="$t('register.mobileCaptchaPlaceholder')" maxlength="6" />
                  <el-button type="primary" :disabled="!canSendMobileCaptcha" @click="sendMobileCaptcha">
                    {{ countdown > 0 ? `${countdown}${$t('register.secondsLater')}` : $t('register.sendCaptcha') }}
                  </el-button>
                </div>
              </div>
            </template>

            <div class="field-group">
              <label for="reg-password" class="field-label">{{ currentLanguage === 'en' ? 'Password' : 'Kata Sandi' }}</label>
              <el-input id="reg-password" v-model="form.password" :placeholder="$t('register.passwordPlaceholder')" type="password" show-password />
            </div>

            <div class="field-group">
              <label for="reg-confirm" class="field-label">{{ currentLanguage === 'en' ? 'Confirm Password' : 'Konfirmasi Kata Sandi' }}</label>
              <el-input id="reg-confirm" v-model="form.confirmPassword" :placeholder="$t('register.confirmPasswordPlaceholder')" type="password" show-password />
            </div>

            <div class="field-group" v-if="!enableMobileRegister">
              <label for="reg-captcha" class="field-label">Captcha</label>
              <div class="captcha-row">
                <el-input id="reg-captcha" v-model="form.captcha" :placeholder="$t('register.captchaPlaceholder')" />
                <button type="button" class="captcha-btn" @click="fetchCaptcha" aria-label="Segarkan captcha">
                  <img v-if="captchaUrl" :src="captchaUrl" alt="Kode Captcha" class="captcha-img" />
                  <span v-else class="captcha-fallback">Muat Ulang</span>
                </button>
              </div>
            </div>

            <div class="auth-links">
              <button type="button" class="link-btn" @click="goToLogin">{{ $t('register.goToLogin') }}</button>
            </div>
          </div>

          <button type="submit" class="submit-btn">{{ $t('register.registerButton') }}</button>

          <p class="auth-legal">
            {{ $t('register.agreeTo') }}
            <a href="#" @click.prevent="openPage('/user-agreement.html')">{{ $t('register.userAgreement') }}</a>
            {{ $t('login.and') }}
            <a href="#" @click.prevent="openPage('/privacy-policy.html')">{{ $t('register.privacyPolicy') }}</a>
          </p>
        </form>
      </section>
    </main>

    <version-footer />
  </div>
</template>

<script>
import Api from '@/apis/api';
import VersionFooter from '@/components/VersionFooter.vue';
import { getUUID, goToPage, showDanger, showSuccess, sm2Encrypt, validateMobile } from '@/utils';
import { mapState } from 'vuex';
import i18n, { changeLanguage } from '@/i18n';

// Bahasa

export default {
  name: 'register',
  components: {
    VersionFooter
  },
  computed: {
    ...mapState({
      allowUserRegister: state => state.pubConfig.allowUserRegister,
      enableMobileRegister: state => state.pubConfig.enableMobileRegister,
      mobileAreaList: state => state.pubConfig.mobileAreaList,
      sm2PublicKey: state => state.pubConfig.sm2PublicKey,
    }),
 // AmbilBahasa
    currentLanguage() {
      return i18n.locale === "en" ? "en" : "id";
    },
    canSendMobileCaptcha() {
      return this.countdown === 0 && validateMobile(this.form.mobile, this.form.areaCode);
    }
  },
  data() {
    return {
      form: {
        username: '',
        password: '',
        confirmPassword: '',
        captcha: '',
        captchaId: '',
        areaCode: '+62',
        mobile: '',
        mobileCaptcha: ''
      },
      captchaUrl: '',
      countdown: 0,
      timer: null,
    }
  },
  mounted() {
    this.$store.dispatch('fetchPubConfig').then(() => {
      if (!this.allowUserRegister) {
        showDanger(this.$t('register.notAllowRegister'));
        setTimeout(() => {
          goToPage('/login');
        }, 1500);
      }
    });
    this.fetchCaptcha();
  },
  methods: {
    switchLang(lang) {
      changeLanguage(lang);
    },
    openPage(url) {
      const lang = this.$i18n ? this.$i18n.locale : 'id';
      if (!lang.startsWith('zh')) {
        url = url.replace('.html', '-en.html');
      }
      window.open(url, '_blank');
    },
 // CaptchaAmbil
    fetchCaptcha() {
      this.form.captchaId = getUUID();
      Api.user.getCaptcha(this.form.captchaId, (res) => {
        if (res.status === 200) {
          const blob = new Blob([res.data], { type: res.data.type });
          this.captchaUrl = URL.createObjectURL(blob);

        } else {
          console.error('Captcha gagal dimuat:', res);
          showDanger(this.$t('register.captchaLoadFailed'));
        }
      });
    },

 // Verifikasi
    validateInput(input, message) {
      if (!input.trim()) {
        showDanger(message);
        return false;
      }
      return true;
    },

 // KirimCaptcha
    sendMobileCaptcha() {
      if (!validateMobile(this.form.mobile, this.form.areaCode)) {
        showDanger(this.$t('register.inputCorrectMobile'));
        return;
      }

 // VerifikasiCaptcha
      if (!this.validateInput(this.form.captcha, this.$t('register.inputCaptcha'))) {
        this.fetchCaptcha();
        return;
      }

 // 
      if (this.timer) {
        clearInterval(this.timer);
        this.timer = null;
      }

 // 
      this.countdown = 60;
      this.timer = setInterval(() => {
        if (this.countdown > 0) {
          this.countdown--;
        } else {
          clearInterval(this.timer);
          this.timer = null;
        }
      }, 1000);

 // KirimCaptcha
      Api.user.sendSmsVerification({
        phone: this.form.areaCode + this.form.mobile,
        captcha: this.form.captcha,
        captchaId: this.form.captchaId
      }, (res) => {
        showSuccess(this.$t('register.captchaSendSuccess'));
      }, (err) => {
        showDanger(err.data.msg || this.$t('register.captchaSendFailed'));
        this.countdown = 0;
        this.fetchCaptcha();
      });
    },

 // Daftar
    async register() {
      if (this.enableMobileRegister) {
 // DaftarVerifikasi
        if (!validateMobile(this.form.mobile, this.form.areaCode)) {
          showDanger(this.$t('register.inputCorrectMobile'));
          return;
        }
        if (!this.form.mobileCaptcha) {
          showDanger(this.$t('register.requiredMobileCaptcha'));
          return;
        }
      } else {
 // PenggunaDaftarVerifikasi
        if (!this.validateInput(this.form.username, this.$t('register.requiredUsername'))) {
          return;
        }
      }

 // VerifikasiKata Sandi
      if (!this.validateInput(this.form.password, this.$t('register.requiredPassword'))) {
        return;
      }
      if (this.form.password !== this.form.confirmPassword) {
        showDanger(this.$t('register.passwordsNotMatch'))
        return
      }
 // VerifikasiCaptcha
      if (!this.validateInput(this.form.captcha, this.$t('register.requiredCaptcha'))) {
        return;
      }
      let encryptedPassword;
      if (this.sm2PublicKey && this.sm2PublicKey.trim()) {
        try {
          const captchaAndPassword = this.form.captcha + this.form.password;
          encryptedPassword = sm2Encrypt(this.sm2PublicKey, captchaAndPassword);
        } catch (error) {
          console.error("Enkripsi kata sandi gagal:", error);
          showDanger(this.$t('sm2.encryptionFailed'));
          return;
        }
      } else {
        encryptedPassword = this.form.password;
      }

      let plainUsername;
      if (this.enableMobileRegister) {
        plainUsername = this.form.areaCode + this.form.mobile;
      } else {
        plainUsername = this.form.username;
      }

      const registerData = {
        username: plainUsername,
        password: encryptedPassword,
        captcha: this.form.captcha,
        captchaId: this.form.captchaId,
        mobileCaptcha: this.form.mobileCaptcha
      };

      Api.user.register(registerData, ({ data }) => {
        showSuccess(this.$t('register.registerSuccess'))
        goToPage('/login')
      }, (err) => {
        showDanger(err.data.msg || this.$t('register.registerFailed'))
 if (err.data != null && err.data.msg != null && err.data.msg.indexOf('Captcha') > -1) {
          this.fetchCaptcha()
        }
      })
    },

    goToLogin() {
      goToPage('/login')
    }
  },
  beforeDestroy() {
    if (this.timer) {
      clearInterval(this.timer);
    }
  }
}
</script>

<style lang="scss" scoped>
@import './auth.scss';

.send-captcha-btn {
  margin-right: -5px;
  min-width: 100px;
  height: 40px;
  line-height: 40px;
  border-radius: 4px;
  font-size: 14px;
  background: rgb(87, 120, 255);
  border: none;
  padding: 0px;

  &:disabled {
    background: #c0c4cc;
    cursor: not-allowed;
  }
}
</style>
