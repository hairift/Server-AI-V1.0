import Vue from 'vue';
import VueI18n from 'vue-i18n';
import id from './id';
import en from './en';

import idLocale from 'element-ui/lib/locale/lang/id';
import enLocale from 'element-ui/lib/locale/lang/en';

Vue.use(VueI18n);

// Bahasa default selalu Bahasa Indonesia ('id'), kecuali pengguna memilih English ('en')
const getDefaultLanguage = () => {
  const savedLang = localStorage.getItem('userLanguage');
  if (savedLang === 'en') {
    return 'en';
  }
  return 'id';
};

const i18n = new VueI18n({
  locale: getDefaultLanguage(),
  fallbackLocale: 'id',
  messages: {
    'id': { ...idLocale, ...id },
    'en': { ...enLocale, ...en }
  }
});

export default i18n;

// Ubah bahasa antarmuka secara real-time ('id' atau 'en')
export const changeLanguage = (lang) => {
  const target = lang === 'en' ? 'en' : 'id';
  i18n.locale = target;
  localStorage.setItem('userLanguage', target);
  document.documentElement.setAttribute('lang', target);
  if (Vue.prototype.$eventBus) {
    Vue.prototype.$eventBus.$emit('languageChanged', target);
  }
};
