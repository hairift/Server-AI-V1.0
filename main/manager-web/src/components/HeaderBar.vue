<template>
  <el-header class="header">
    <div class="header-container">
      <!-- Brand MrGreat & UCIC -->
      <div class="header-left" @click="handleRouter('home')" role="button" tabindex="0" @keyup.enter="handleRouter('home')">
        <img loading="lazy" alt="Maskot MrGreat" src="@/assets/mrgreat-mascot.png" class="logo-img" />
        <div class="brand-wordmark">
          <span class="brand-title">MrGreat</span>
          <span class="brand-org">UCIC AI Server</span>
        </div>
      </div>

      <!-- Navigasi Utama Konsol MrGreat (Custom SVG Icons) -->
      <nav class="header-center" aria-label="Navigasi Utama">
        <button type="button" class="equipment-management" :class="{
          'active-tab':
            $route.path === '/home' ||
            $route.path === '/role-config' ||
            $route.path === '/device-management',
        }" @click="handleRouter('home')">
          <svg class="nav-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            <rect x="3" y="4" width="18" height="14" rx="2" />
            <path d="M8 21h8M12 18v3M9 10h.01M15 10h.01" />
          </svg>
          <span class="nav-text">{{ $t("header.smartManagement") }}</span>
        </button>

        <button type="button" v-if="!userInfo.superAdmin && featureStatus.voiceClone" class="equipment-management"
          :class="{ 'active-tab': $route.path === '/voice-clone-management' }"
          @click="handleRouter('voiceCloneManagement')">
          <svg class="nav-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            <path d="M12 2a3 3 0 0 0-3 3v7a3 3 0 0 0 6 0V5a3 3 0 0 0-3-3Z" />
            <path d="M19 10v2a7 7 0 0 1-14 0v-2M12 19v3" />
          </svg>
          <span class="nav-text">{{ $t("header.voiceCloneManagement") }}</span>
        </button>

        <el-dropdown v-if="userInfo.superAdmin && featureStatus.voiceClone" trigger="click"
          class="equipment-management more-dropdown" :class="{
            'active-tab':
              $route.path === '/voice-clone-management' ||
              $route.path === '/voice-resource-management',
          }" @visible-change="handleVoiceCloneDropdownVisibleChange">
          <span class="el-dropdown-link">
            <svg class="nav-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
              <path d="M12 2a3 3 0 0 0-3 3v7a3 3 0 0 0 6 0V5a3 3 0 0 0-3-3Z" />
              <path d="M19 10v2a7 7 0 0 1-14 0v-2M12 19v3" />
            </svg>
            <span class="nav-text">{{ $t("header.voiceCloneManagement") }}</span>
            <i class="el-icon-arrow-down" :class="{ 'rotate-down': voiceCloneDropdownVisible }"></i>
          </span>
          <el-dropdown-menu slot="dropdown">
            <el-dropdown-item
              :class="{ 'active-dropdown-item': $route.path === '/voice-clone-management' }"
              @click.native="handleRouter('voiceCloneManagement')"
            >
              {{ $t("header.voiceCloneManagement") }}
            </el-dropdown-item>
            <el-dropdown-item
              :class="{ 'active-dropdown-item': $route.path === '/voice-resource-management' }"
              @click.native="handleRouter('voiceResourceManagement')"
            >
              {{ $t("header.voiceResourceManagement") }}
            </el-dropdown-item>
          </el-dropdown-menu>
        </el-dropdown>

        <button type="button" v-if="userInfo.superAdmin" class="equipment-management"
          :class="{ 'active-tab': $route.path === '/model-config' }" @click="handleRouter('modelConfig')">
          <svg class="nav-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            <circle cx="12" cy="12" r="3" />
            <path d="M12 2v3M12 19v3M4.93 4.93l2.12 2.12M16.95 16.95l2.12 2.12M2 12h3M19 12h3M4.93 19.07l2.12-2.12M16.95 7.05l2.12-2.12" />
          </svg>
          <span class="nav-text">{{ $t("header.modelConfig") }}</span>
        </button>

        <button type="button" v-if="featureStatus.knowledgeBase" class="equipment-management"
          :class="{ 'active-tab': $route.path === '/knowledge-base-management' || $route.path === '/knowledge-file-upload' }"
          @click="handleRouter('knowledgeBaseManagement')">
          <svg class="nav-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            <path d="M4 19.5v-15A2.5 2.5 0 0 1 6.5 2H20v20H6.5a2.5 2.5 0 0 1 0-5H20" />
          </svg>
          <span class="nav-text">{{ $t("header.knowledgeBase") }}</span>
        </button>

        <button type="button" v-if="featureStatus.addressBook" class="equipment-management"
          :class="{ 'active-tab': $route.path === '/address-book-management' }"
          @click="handleRouter('addressBookManagement')">
          <svg class="nav-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
            <path d="M16 21v-2a4 4 0 0 0-4-4H6a4 4 0 0 0-4 4v2" />
            <circle cx="9" cy="7" r="4" />
            <path d="M22 21v-2a4 4 0 0 0-3-3.87M16 3.13a4 4 0 0 1 0 7.75" />
          </svg>
          <span class="nav-text">{{ $t("header.addressBook") }}</span>
        </button>

        <el-dropdown v-if="userInfo.superAdmin" trigger="click" class="equipment-management more-dropdown" :class="{
          'active-tab':
            $route.path === '/dict-management' ||
            $route.path === '/params-management' ||
            $route.path === '/provider-management' ||
            $route.path === '/server-side-management' ||
            $route.path === '/agent-template-management' ||
            $route.path === '/ota-management' ||
            $route.path === '/user-management' ||
            $route.path === '/feature-management' ||
            $route.path === '/replacement-word-management'
        }" @visible-change="handleParamDropdownVisibleChange">
          <span class="el-dropdown-link">
            <svg class="nav-svg" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">
              <line x1="4" y1="6" x2="20" y2="6" />
              <line x1="4" y1="12" x2="20" y2="12" />
              <line x1="4" y1="18" x2="20" y2="18" />
            </svg>
            <span class="nav-text">{{ $t("header.paramDictionary") }}</span>
            <i class="el-icon-arrow-down" :class="{ 'rotate-down': paramDropdownVisible }"></i>
          </span>
          <el-dropdown-menu slot="dropdown">
            <el-dropdown-item
              :class="{ 'active-dropdown-item': $route.path === '/params-management' }"
              @click.native="handleRouter('paramManagement')"
            >
              {{ $t("header.paramManagement") }}
            </el-dropdown-item>
            <el-dropdown-item
              :class="{ 'active-dropdown-item': $route.path === '/user-management' }"
              @click.native="handleRouter('userManagement')"
            >
              {{ $t("header.userManagement") }}
            </el-dropdown-item>
            <el-dropdown-item
              :class="{ 'active-dropdown-item': $route.path === '/ota-management' }"
              @click.native="handleRouter('otaManagement')"
            >
              {{ $t("header.otaManagement") }}
            </el-dropdown-item>
            <el-dropdown-item
              :class="{ 'active-dropdown-item': $route.path === '/dict-management' }"
              @click.native="handleRouter('dictManagement')"
            >
              {{ $t("header.dictManagement") }}
            </el-dropdown-item>
            <el-dropdown-item
              :class="{ 'active-dropdown-item': $route.path === '/provider-management' }"
              @click.native="handleRouter('providerManagement')"
            >
              {{ $t("header.providerManagement") }}
            </el-dropdown-item>
            <el-dropdown-item
              :class="{ 'active-dropdown-item': $route.path === '/agent-template-management' }"
              @click.native="handleRouter('agentTemplate')"
            >
              {{ $t("header.agentTemplate") }}
            </el-dropdown-item>
            <el-dropdown-item
              :class="{ 'active-dropdown-item': $route.path === '/replacement-word-management' }"
              @click.native="handleRouter('replacementWordManagement')"
            >
              {{ $t("header.replacementWordManagement") }}
            </el-dropdown-item>
            <el-dropdown-item
              :class="{ 'active-dropdown-item': $route.path === '/server-side-management' }"
              @click.native="handleRouter('serverSideManagement')"
            >
              {{ $t("header.serverSideManagement") }}
            </el-dropdown-item>
            <el-dropdown-item
              :class="{ 'active-dropdown-item': $route.path === '/feature-management' }"
              @click.native="handleRouter('featureManagement')"
            >
              {{ $t("header.featureManagement") }}
            </el-dropdown-item>
          </el-dropdown-menu>
        </el-dropdown>
      </nav>

      <!-- Elemen Kanan: Pengalih Bahasa ID/EN & Profil -->
      <div class="header-right">
        <div class="lang-switch-group" role="group" aria-label="Pilihan Bahasa">
          <button type="button" class="lang-btn" :class="{ active: currentLanguage === 'id' }" @click="switchLang('id')">ID</button>
          <button type="button" class="lang-btn" :class="{ active: currentLanguage === 'en' }" @click="switchLang('en')">EN</button>
        </div>
        <img loading="lazy" alt="Profil Muhammad Arif Triyana" src="@/assets/owner-arif-triyana.png" class="avatar-img" @click="handleAvatarClick" />
        <span class="el-user-dropdown" @click="handleAvatarClick">
          {{ userInfo.username || "Muhammad Arif Triyana" }}
          <i class="el-icon-arrow-down el-icon--right" :class="{ 'rotate-down': userMenuVisible }"></i>
        </span>
        <el-cascader :options="userMenuOptions" trigger="click" :props="cascaderProps"
          style="width: 0px; overflow: hidden" :show-all-levels="false" @change="handleCascaderChange"
          @visible-change="handleUserMenuVisibleChange" ref="userCascader">
          <template slot-scope="{ data }">
            <span>{{ data.label }}</span>
          </template>
        </el-cascader>
      </div>
    </div>

 <!-- UbahKata Sandi -->
    <ChangePasswordDialog v-model="isChangePasswordDialogVisible" />
  </el-header>
</template>

<script>
import Api from "@/apis/api";
import i18n, { changeLanguage } from "@/i18n";
import featureManager from "@/utils/featureManager"; // 
import { mapActions, mapState } from "vuex";
import ChangePasswordDialog from "./ChangePasswordDialog.vue"; // UbahKata Sandi

export default {
  name: "HeaderBar",
  components: {
    ChangePasswordDialog,
  },
 props: ["devices"], // TerimaPerangkatDaftar
  data() {
    return {
      search: "",
 isChangePasswordDialogVisible: false, // UbahKata Sandi
      paramDropdownVisible: false,
      voiceCloneDropdownVisible: false,
 userMenuVisible: false, // PenggunaStatus
 menuVisibleTimer: null, // , 
 // Cascader Konfigurasi
      cascaderProps: {
        expandTrigger: "click",
        value: "value",
        label: "label",
        children: "children",
      },
 // Konfigurasi
      routerPaths: {
        home: "/home",
        modelConfig: "/model-config",
        knowledgeBaseManagement: "/knowledge-base-management",
        addressBookManagement: "/address-book-management",
        voiceCloneManagement: "/voice-clone-management",
        voiceResourceManagement: "/voice-resource-management",
        paramManagement: "/params-management",
        userManagement: "/user-management",
        otaManagement: "/ota-management",
        dictManagement: "/dict-management",
        providerManagement: "/provider-management",
        agentTemplate: "/agent-template-management",
        replacementWordManagement: "/replacement-word-management",
        serverSideManagement: "/server-side-management",
        featureManagement: "/feature-management",
      }
    };
  },
  computed: {
    ...mapState({
      featureStatus: (state) => ({
 voiceClone: state.pubConfig.systemWebMenu?.features?.voiceClone?.enabled, // Kloning SuaraStatus
 knowledgeBase: state.pubConfig.systemWebMenu?.features?.knowledgeBase?.enabled, // Basis PengetahuanStatus
 addressBook: state.pubConfig.systemWebMenu?.features?.addressBook?.enabled, // Status
      }),
      userInfo: (state) => state.userInfo,
    }),
    currentLanguage() {
      return i18n.locale === "en" ? "en" : "id";
    },
    currentLanguageText() {
      return this.currentLanguage === "en" ? "English" : "Bahasa Indonesia";
    },
    // Opsi menu pengguna (hanya ID & EN)
    userMenuOptions() {
      return [
        {
          label: this.currentLanguageText,
          value: "language",
          children: [
            {
              label: "Bahasa Indonesia",
              value: "id",
            },
            {
              label: "English",
              value: "en",
            },
          ],
        },
        {
          label: this.$t("header.changePassword"),
          value: "changePassword",
        },
        {
          label: this.$t("header.logout"),
          value: "logout",
        },
      ];
    },
  },
  async mounted() {
    if (localStorage.getItem("token") && !this.userInfo?.id) {
      Api.user.getUserInfo(({ data }) => {
        if (data?.code === 0 && data.data) {
          this.$store.commit("setUserInfo", data.data);
        }
      });
    }
    await this.loadFeatureStatus();
  },
  methods: {
    switchLang(lang) {
      changeLanguage(lang);
    },
    handleRouter(type) {
      this.$router.push(this.routerPaths[type]);
    },
 // MuatStatus
    async loadFeatureStatus() {
 // featureManagerInisialisasi
      await featureManager.waitForInitialization();
    },
 // UbahKata Sandi
    showChangePasswordDialog() {
      this.isChangePasswordDialogVisible = true;
 // : UbahKata SandiPenggunaStatus
      this.userMenuVisible = false;
    },
 // KeluarMasuk
    async handleLogout() {
      try {
 // Vuex logout action
        await this.logout();
        this.$message.success({
          message: this.$t("message.success"),
          showClose: true,
        });
      } catch (error) {
        console.error("Gagal keluar dari sesi:", error);
        this.$message.error({
          message: this.$t("message.error"),
          showClose: true,
        });
      }
    },
 // ParameterKamusStatus
    handleParamDropdownVisibleChange(visible) {
      this.paramDropdownVisible = visible;
    },

 // Kloning SuaraStatus
    handleVoiceCloneDropdownVisibleChange(visible) {
      this.voiceCloneDropdownVisible = visible;
    },
 // datakey
 // Proses Cascader Pilih
    handleCascaderChange(value) {
      if (!value || value.length === 0) {
        return;
      }

      const action = value[value.length - 1];

 // ProsesBahasa
      if (value.length === 2 && value[0] === "language") {
        this.changeLanguage(action);
      } else {
 // ProsesAksi
        switch (action) {
          case "changePassword":
            this.showChangePasswordDialog();
            break;
          case "logout":
            this.handleLogout();
            break;
        }
      }

 // AksiPilih
      setTimeout(() => {
        this.completeResetCascader();
      }, 300);
    },

 // Bahasa
    changeLanguage(lang) {
      changeLanguage(lang);
      this.$message.success({
        message: this.$t("message.success"),
        showClose: true,
      });
 // : BahasaPenggunaStatus
      this.userMenuVisible = false;
    },

 // Pilih
    completeResetCascader() {
      if (this.$refs.userCascader) {
        try {
 // Pilih
 // 1. clearValue
          if (this.$refs.userCascader.clearValue) {
            this.$refs.userCascader.clearValue();
          }

 // 2. 
          if (this.$refs.userCascader.$data) {
            this.$refs.userCascader.$data.selectedPaths = [];
            this.$refs.userCascader.$data.displayLabels = [];
            this.$refs.userCascader.$data.inputValue = "";
            this.$refs.userCascader.$data.checkedValue = [];
            this.$refs.userCascader.$data.showAllLevels = false;
          }

 // 3. AksiDOMStatus
          const menuElement = this.$refs.userCascader.$refs.menu;
          if (menuElement && menuElement.$el) {
            const activeItems = menuElement.$el.querySelectorAll(
              ".el-cascader-node.is-active"
            );
            activeItems.forEach((item) => item.classList.remove("is-active"));

            const checkedItems = menuElement.$el.querySelectorAll(
              ".el-cascader-node.is-checked"
            );
            checkedItems.forEach((item) => item.classList.remove("is-checked"));
          }

          console.log("Cascader values cleared");
        } catch (error) {
          console.error("Gagal mengosongkan pilihan:", error);
        }
      }
    },

 // cascader
    handleAvatarClick() {
      if (this.$refs.userCascader) {
 // Status
        this.userMenuVisible = !this.userMenuVisible;

 // Pilih
        if (!this.userMenuVisible) {
          this.completeResetCascader();
        }

 // Status
        try {
 // toggleDropDownVisible
          this.$refs.userCascader.toggleDropDownVisible(this.userMenuVisible);
        } catch (error) {
 // toggleGagal, 
          if (this.$refs.userCascader.$refs.menu) {
            this.$refs.userCascader.$refs.menu.showMenu(this.userMenuVisible);
          } else {
            console.error("Cannot access menu component");
          }
        }
      }
    },

 // ProsesPengguna
    handleUserMenuVisibleChange(visible) {
      if (this.menuVisibleTimer) return;
      this.menuVisibleTimer = setTimeout(() => {
        this.userMenuVisible = visible;
        clearTimeout(this.menuVisibleTimer);
        this.menuVisibleTimer = null;
      }, 100);

 // Tutup, Pilih
      if (!visible) {
        this.completeResetCascader();
      }
    },

 // mapActions Vuex logout action
    ...mapActions(["logout"]),
  },
};
</script>

<style lang="scss" scoped>
.header {
  background: linear-gradient(180deg, #dfeafe, #eff4ff);
  height: 63px !important;
  min-width: 900px;
  overflow: visible;
}

.header-container {
  display: flex;
  justify-content: space-between;
  align-items: center;
  height: 100%;
  padding: 0 10px;
}

.header-left {
  display: flex;
  align-items: center;
  gap: 10px;
  min-width: 130px;
  cursor: pointer;
}

.logo-img {
  width: 42px;
  height: 42px;
}

.brand-img {
  height: 20px;
}

.header-center {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 4px;
  flex: 1;
  min-width: 0;
  padding: 0 8px;
}

.header-right {
  display: flex;
  align-items: center;
  gap: 8px;
  justify-content: flex-end;
  flex-shrink: 0;
}

.brand-wordmark {
  display: flex;
  flex-direction: column;
  align-items: flex-start;
  line-height: 1.1;
}

.brand-title {
  font-weight: 800;
  font-size: 16px;
  color: var(--color-brand);
  letter-spacing: -0.02em;
}

.brand-org {
  font-size: 11px;
  font-weight: 600;
  color: var(--color-ink-muted);
}

.lang-switch-group {
  display: inline-flex;
  align-items: center;
  border: 1px solid var(--color-border-strong);
  border-radius: var(--radius-sm);
  overflow: hidden;
  background: var(--color-surface-subtle);
  margin-right: 6px;
}

.lang-btn {
  border: none;
  background: transparent;
  color: var(--color-ink-muted);
  font-size: 12px;
  font-weight: 700;
  padding: 5px 9px;
  transition: background-color var(--dur-micro) var(--ease-out), color var(--dur-micro) var(--ease-out);
}

.lang-btn.active {
  background-color: var(--color-brand);
  color: var(--color-ink-inverse);
}

.equipment-management {
  border: none;
  background: transparent;
  color: var(--color-ink-secondary);
  font-family: var(--font-sans);
  font-weight: 600;
  font-size: 13px;
  display: inline-flex;
  align-items: center;
  gap: 7px;
  padding: 7px 12px;
  min-height: 36px;
  border-radius: var(--radius-sm);
  transition: background-color var(--dur-micro) var(--ease-out), color var(--dur-micro) var(--ease-out);
}

.equipment-management:hover:not(.active-tab) {
  background-color: var(--color-surface-subtle);
  color: var(--color-brand);
}

.nav-svg {
  width: 16px;
  height: 16px;
  flex-shrink: 0;
}

.equipment-management.active-tab {
  color: var(--color-ink-inverse) !important;
  background-color: var(--color-brand);
  border-radius: var(--radius-sm);
  position: relative;
}

.equipment-management.active-tab .el-dropdown-link {
  color: var(--color-ink-inverse) !important;
}

.equipment-management img {
  width: 15px;
  height: 13px;
}

.avatar-img {
  width: 28px;
  height: 28px;
  border-radius: 50%;
  object-fit: cover;
  border: 1.5px solid var(--color-border-strong);
  flex-shrink: 0;
  cursor: pointer;
}

.el-user-dropdown {
  cursor: pointer;
}

/* Teks - */
.nav-text {
  white-space: normal;
  text-align: center;
  line-height: 1.2;
}

.el-dropdown-link {
  display: flex;
  align-items: center;
  gap: 7px;
}

/* Respons */
@media (max-width: 1200px) {
  .header-center {
    gap: 14px;
  }

  .equipment-management {
    min-width: 80px;
    font-size: 10px;
  }
}

.equipment-management.more-dropdown {
  position: relative;
}

.equipment-management.more-dropdown .el-dropdown-menu {
  position: absolute;
  right: 0;
  min-width: 120px;
  margin-top: 5px;
}

.el-dropdown-menu__item {
  min-width: 60px;
  padding: 8px 20px;
  font-size: 14px;
  color: #606266;
  white-space: nowrap;
}

/* */
.rotate-down {
  transform: rotate(180deg);
  transition: transform 0.3s ease;
}

.el-icon-arrow-down {
  transition: transform 0.3s ease;
}
</style>
