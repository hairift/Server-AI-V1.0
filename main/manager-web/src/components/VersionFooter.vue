<template>
  <footer class="mrgreat-footer">
    <div class="footer-content">
      <img src="@/assets/ucic-logo.png" alt="Logo UCIC" class="footer-ucic-logo" />
      <span class="footer-text">
        © {{ year || '2026' }} <strong>MrGreat Server</strong> {{ version ? `v${version}` : 'v1.0.0' }} · Universitas Catur Insan Cendekia (UCIC) · Muhammad Arif Triyana
      </span>
    </div>
  </footer>
</template>

<script>
import { mapState } from 'vuex';

export default {
  name: 'VersionFooter',
  computed: {
    ...mapState({
      version: state => state.pubConfig.version,
      name: state => state.pubConfig.name,
      year: state => state.pubConfig.year
    })
  },
  mounted() {
    this.$store.dispatch('fetchPubConfig');
  }
}
</script>

<style scoped>
.mrgreat-footer {
  padding: 12px 16px;
  border-top: 1px solid var(--color-border);
  background-color: var(--color-surface);
}

.footer-content {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  flex-wrap: wrap;
}

.footer-ucic-logo {
  height: 18px;
  width: auto;
  object-fit: contain;
}

.footer-text {
  color: var(--color-ink-muted);
  font-size: 12px;
}

.footer-text strong {
  color: var(--color-brand);
  font-weight: 600;
}
</style>
