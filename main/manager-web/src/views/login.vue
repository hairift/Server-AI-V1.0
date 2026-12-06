<template>
  <div class="auth-page">
    <header class="auth-topbar">
      <div class="auth-brand">
        <img src="@/assets/mrgreat-mascot.png" alt="Maskot MrGreat" class="auth-mascot-sm" />
        <span class="auth-brand-name">MrGreat Server</span>
      </div>
      <div class="auth-lang-toggle" role="group" aria-label="Pilihan Bahasa">
        <button type="button" class="lang-pill" :class="{ active: currentLanguage === 'id' }" @click="changeLanguage('id')">ID</button>
        <button type="button" class="lang-pill" :class="{ active: currentLanguage === 'en' }" @click="changeLanguage('en')">EN</button>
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
              ? 'Low-latency ESP32 voice AI server with built-in UCIC campus knowledge base and multi-provider routing.'
              : 'Server AI suara ESP32 berlatensi rendah dengan basis pengetahuan kampus UCIC bawaan dan dukungan penyedia AI Indonesia.' }}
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
        <form class="auth-card" @submit.prevent="login" novalidate>
          <div class="auth-card-head">
            <h2 class="auth-title">{{ $t("login.title") }}</h2>
            <p class="auth-subtitle">{{ $t("login.welcome") }}</p>
          </div>

          <div class="auth-fields">
            <template v-if="!isMobileLogin">
              <div class="field-group">
                <label for="login-username" class="field-label">
                  {{ currentLanguage === 'en' ? 'Username' : 'Nama Pengguna' }}
                </label>
                <el-input id="login-username" v-model="form.username" :placeholder="$t('login.usernamePlaceholder')" />
              </div>
            </template>

            <template v-else>
              <div class="field-group">
                <label for="login-mobile" class="field-label">
                  {{ currentLanguage === 'en' ? 'Mobile Number' : 'Nomor Ponsel' }}
                </label>
                <div class="mobile-input-row">
                  <el-select v-model="form.areaCode" class="area-select" filterable>
                    <el-option v-for="item in mobileAreaList" :key="item.key" :label="`${item.name} (${item.key})`" :value="item.key" />
                  </el-select>
                  <el-input id="login-mobile" v-model="form.mobile" :placeholder="$t('login.mobilePlaceholder')" />
                </div>
              </div>
            </template>

            <div class="field-group">
              <label for="login-password" class="field-label">
                {{ currentLanguage === 'en' ? 'Password' : 'Kata Sandi' }}
              </label>
              <el-input id="login-password" v-model="form.password" :placeholder="$t('login.passwordPlaceholder')" type="password" show-password />
            </div>

            <div class="field-group">
              <label for="login-captcha" class="field-label">Captcha</label>
              <div class="captcha-row">
                <el-input id="login-captcha" v-model="form.captcha" :placeholder="$t('login.captchaPlaceholder')" />
                <button type="button" class="captcha-btn" @click="fetchCaptcha" aria-label="Segarkan kode captcha">
                  <img v-if="captchaUrl" :src="captchaUrl" alt="Kode Captcha" class="captcha-img" />
                  <span v-else class="captcha-fallback">Muat Ulang</span>
                </button>
              </div>
            </div>

            <div class="auth-links">
              <button v-if="allowUserRegister" type="button" class="link-btn" @click="goToRegister">
                {{ $t("login.register") }}
              </button>
              <button v-if="enableMobileRegister" type="button" class="link-btn" @click="goToForgetPassword">
                {{ $t("login.forgetPassword") }}
              </button>
            </div>
          </div>

          <button type="submit" class="submit-btn">{{ $t("login.login") }}</button>

          <div class="login-type-container" v-if="enableMobileRegister">
            <button type="button" class="mode-switch-btn" :class="{ active: !isMobileLogin }" @click="switchLoginType('username')">
              <i class="el-icon-user" aria-hidden="true"></i>
              <span>{{ $t('login.usernameLogin') }}</span>
            </button>
            <button type="button" class="mode-switch-btn" :class="{ active: isMobileLogin }" @click="switchLoginType('mobile')">
              <i class="el-icon-mobile-phone" aria-hidden="true"></i>
              <span>{{ $t('login.mobileLogin') }}</span>
            </button>
          </div>

          <p class="auth-legal">
            {{ $t("login.agreeTo") }}
            <a href="#" @click.prevent="openPage('/user-agreement.html')">{{ $t("login.userAgreement") }}</a>
            {{ $t("login.and") }}
            <a href="#" @click.prevent="openPage('/privacy-policy.html')">{{ $t("login.privacyPolicy") }}</a>
          </p>
        </form>
      </section>
    </main>

    <version-footer />
  </div>
</template>

<script>
import Api from "@/apis/api";
import VersionFooter from "@/components/VersionFooter.vue";
import i18n, { changeLanguage } from "@/i18n";
import { getUUID, goToPage, showDanger, showSuccess, sm2Encrypt, validateMobile } from "@/utils";
import { mapState } from "vuex";
import featureManager from "@/utils/featureManager";

export default {
  name: "login",
  components: {
    VersionFooter,
  },
  computed: {
    ...mapState({
      allowUserRegister: (state) => state.pubConfig.allowUserRegister,
      enableMobileRegister: (state) => state.pubConfig.enableMobileRegister,
      mobileAreaList: (state) => state.pubConfig.mobileAreaList,
      sm2PublicKey: (state) => state.pubConfig.sm2PublicKey,
    }),
    currentLanguage() {
      return i18n.locale === "en" ? "en" : "id";
    },
    currentLanguageText() {
      return this.currentLanguage === "en" ? "English" : "Bahasa Indonesia";
    },
  },
  data() {
    return {
      activeName: "username",
      form: {
        username: "",
        password: "",
        captcha: "",
        captchaId: "",
        areaCode: "+62",
        mobile: "",
      },
      captchaUuid: "",
      captchaUrl: "",
      isMobileLogin: false,
      languageDropdownVisible: false,
    };
  },
  mounted() {
    this.fetchCaptcha();
    this.$store.dispatch("fetchPubConfig").then(() => {
 // KonfigurasiDefaultMasuk
      this.isMobileLogin = this.enableMobileRegister;
    });
  },
  methods: {
    openPage(url) {
      const lang = this.$i18n ? this.$i18n.locale : 'zh_CN';
      if (!lang.startsWith('zh')) {
        url = url.replace('.html', '-en.html');
      }
      window.open(url, '_blank');
    },
    fetchCaptcha() {
 // ProseslocalstorageAmbilCaptcha
      const token = localStorage.getItem('token')
      if (token) {
        if (this.$route.path !== "/home") {
          this.$router.push("/home");
        }
      } else {
        this.captchaUuid = getUUID();

        Api.user.getCaptcha(this.captchaUuid, (res) => {
          if (res.status === 200) {
            const blob = new Blob([res.data], { type: res.data.type });
            this.captchaUrl = URL.createObjectURL(blob);
          } else {
            showDanger("Gagal memuat captcha，Klik untuk menyegarkan");
          }
        });
      }
    },

 // BahasaStatus
    handleLanguageDropdownVisibleChange(visible) {
      this.languageDropdownVisible = visible;
    },

 // Bahasa
    changeLanguage(lang) {
      changeLanguage(lang);
      this.languageDropdownVisible = false;
      this.$message.success({
        message: this.$t("message.success"),
        showClose: true,
      });
    },

 // Masuk
    switchLoginType(type) {
      this.isMobileLogin = type === "mobile";
 // 
      this.form.username = "";
      this.form.mobile = "";
      this.form.password = "";
      this.form.captcha = "";
      this.fetchCaptcha();
    },

 // Verifikasi
    validateInput(input, messageKey) {
      if (!input.trim()) {
        showDanger(this.$t(messageKey));
        return false;
      }
      return true;
    },
    
    getUserInfo() {
      Api.user.getUserInfo(({ data }) => {
        if (data.code === 0) {
          this.$store.commit("setUserInfo", data.data);
          goToPage("/home");
        } else {
 showDanger("PenggunaAmbilGagal");
        }
      });
    },

    async login() {
      if (this.isMobileLogin) {
 // MasukVerifikasi
        if (!validateMobile(this.form.mobile, this.form.areaCode)) {
          showDanger(this.$t('login.requiredMobile'));
          return;
        }
 // Pengguna
        this.form.username = this.form.areaCode + this.form.mobile;
      } else {
 // PenggunaMasukVerifikasi
        if (!this.validateInput(this.form.username, 'login.requiredUsername')) {
          return;
        }
      }

 // VerifikasiKata Sandi
      if (!this.validateInput(this.form.password, 'login.requiredPassword')) {
        return;
      }
 // VerifikasiCaptcha
      if (!this.validateInput(this.form.captcha, 'login.requiredCaptcha')) {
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

      const plainUsername = this.form.username;

      this.form.captchaId = this.captchaUuid;

      const loginData = {
        username: plainUsername,
        password: encryptedPassword,
        captcha: this.form.captcha,
        captchaId: this.form.captchaId
      };

      Api.user.login(
        loginData,
        ({ data }) => {
          showSuccess(this.$t('login.loginSuccess'));
          this.$store.commit("setToken", JSON.stringify(data.data));
          this.getUserInfo();
        },
        (err) => {
          const errorMessage = (err && err.data && err.data.msg) || (err && err.msg) || "Masuk gagal";
          showDanger(errorMessage);
        }
      );

 // AmbilCaptcha
      setTimeout(() => {
        this.fetchCaptcha();
      }, 1000);
    },

    goToRegister() {
      goToPage("/register");
    },
    goToForgetPassword() {
      goToPage("/retrieve-password");
    }
  },
};
</script>
<style lang="scss" scoped>
@import "./auth.scss";

.login-type-container {
  margin: 10px 20px;
  display: flex;
  justify-content: center;
}

.title-language-dropdown {
  margin-left: auto;
}

.current-language-text {
  margin-left: 4px;
  margin-right: 4px;
  font-size: 12px;
  color: #3d4566;
}

.language-dropdown {
  margin-left: auto;
}

.rotate-down {
  transform: rotate(180deg);
  transition: transform 0.3s ease;
}

.el-icon-arrow-down {
  transition: transform 0.3s ease;
}

:deep(.el-button--primary) {
  background-color: #5778ff;
  border-color: #5778ff;

  &:hover,
  &:focus {
    background-color: #4a6ae8;
    border-color: #4a6ae8;
  }

  &:active {
    background-color: #3d5cd6;
    border-color: #3d5cd6;
  }
}
</style>
