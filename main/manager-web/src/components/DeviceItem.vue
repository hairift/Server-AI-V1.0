<template>
  <article class="device-item">
    <div class="card-head">
      <div class="card-identity">
        <div class="agent-badge" aria-hidden="true">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" width="18" height="18">
            <rect x="4" y="5" width="16" height="12" rx="2.5" />
            <path d="M9 10h.01M15 10h.01M9 14h6M12 2v3" stroke-linecap="round" />
          </svg>
        </div>
        <el-tooltip :content="device.agentName" placement="top" effect="light">
          <h3 class="device-item-title">{{ device.agentName }}</h3>
        </el-tooltip>
      </div>
      <div class="card-head-actions">
        <el-tooltip effect="light" :content="device.systemPrompt || 'Instruksi peran agen'" placement="top" popper-class="device-item-tooltip">
          <button type="button" class="icon-btn" aria-label="Lihat instruksi peran">
            <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" width="16" height="16" aria-hidden="true">
              <circle cx="12" cy="12" r="9" />
              <path d="M12 16v-4M12 8h.01" stroke-linecap="round" />
            </svg>
          </button>
        </el-tooltip>
        <button type="button" class="icon-btn danger" aria-label="Hapus agen" @click.stop="handleDelete">
          <svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.8" width="16" height="16" aria-hidden="true">
            <path d="M3 6h18M8 6V4h8v2M19 6l-1 14H6L5 6" stroke-linecap="round" stroke-linejoin="round" />
          </svg>
        </button>
      </div>
    </div>

    <dl class="model-specs">
      <div class="spec-row">
        <dt>{{ $t('home.languageModel') }}</dt>
        <dd class="spec-val">{{ device.llmModelName || '-' }}</dd>
      </div>
      <div class="spec-row">
        <dt>{{ $t('home.voiceModel') }}</dt>
        <dd class="spec-val">{{ device.ttsModelName || '-' }} <span v-if="device.ttsVoiceName" class="voice-chip">{{ device.ttsVoiceName }}</span></dd>
      </div>
    </dl>

    <div class="card-actions">
      <button type="button" class="settings-btn primary-action" @click="handleConfigure">
        {{ $t('home.configureRole') }}
      </button>
      <button type="button" v-if="featureStatus.voiceprintRecognition" class="settings-btn" @click="handleVoicePrint">
        {{ $t('home.voiceprintRecognition') }}
      </button>
      <button type="button" class="settings-btn" @click="handleDeviceManage">
        {{ $t('home.deviceManagement') }} ({{ device.deviceCount || 0 }})
      </button>
      <button type="button" :disabled="device.memModelId === 'Memory_nomem'"
        :class="['settings-btn', { 'disabled-btn': device.memModelId === 'Memory_nomem' }]"
        @click="handleChatHistory">
        <el-tooltip effect="light" v-if="device.memModelId === 'Memory_nomem'" :content="$t('home.enableMemory')" placement="top">
          <span>{{ $t('home.chatHistory') }}</span>
        </el-tooltip>
        <span v-else>{{ $t('home.chatHistory') }}</span>
      </button>
    </div>

    <div class="version-info">
      <span class="last-conv">{{ $t('home.lastConversation') }}: {{ formattedLastConnectedTime }}</span>
      <div v-if="tags.length" class="tag-row">
        <span v-for="(tag, idx) in tags" :key="idx" class="agent-tag">{{ tag }}</span>
      </div>
    </div>
  </article>
</template>

<script>
export default {
  name: 'DeviceItem',
  props: {
    device: { type: Object, required: true },
    featureStatus: {
      type: Object,
      default: () => ({
        voiceprintRecognition: false,
        voiceClone: false,
        knowledgeBase: false
      })
    }
  },
  data() {
    return { switchValue: false };
  },
  computed: {
    formattedLastConnectedTime() {
      if (!this.device.lastConnectedAt) return this.$t('home.noConversation');
      const lastTime = new Date(this.device.lastConnectedAt);
      const now = new Date();
      const diffMinutes = Math.floor((now - lastTime) / (1000 * 60));

      if (diffMinutes <= 1) {
        return this.$t('home.justNow');
      } else if (diffMinutes < 60) {
        return this.$t('home.minutesAgo', { minutes: diffMinutes });
      } else if (diffMinutes < 24 * 60) {
        const hours = Math.floor(diffMinutes / 60);
        const minutes = diffMinutes % 60;
        return this.$t('home.hoursAgo', { hours, minutes });
      } else {
        return this.device.lastConnectedAt;
      }
    },
    tags() {
      if (!this.device.tags) return [];
      return this.device.tags.map((tag) => tag.tagName);
    }
  },
  methods: {
    handleDelete() {
      this.$emit('delete', this.device);
    },
    handleConfigure() {
      this.$router.push({ path: '/role-config', query: { agentId: this.device.agentId } });
    },
    handleVoicePrint() {
      this.$router.push({ path: '/voice-print', query: { agentId: this.device.agentId } });
    },
    handleDeviceManage() {
      this.$router.push({ path: '/device-management', query: { agentId: this.device.agentId } });
    },
    handleChatHistory() {
      if (this.device.memModelId === 'Memory_nomem') return;
      this.$emit('chat-history', { agentId: this.device.agentId, agentName: this.device.agentName });
    }
  }
};
</script>

<style lang="scss" scoped>
.device-item {
  width: 100%;
  background: var(--color-surface);
  border: 1px solid var(--color-border);
  border-radius: var(--radius-md);
  padding: 20px;
  box-sizing: border-box;
  box-shadow: var(--shadow-sm);
  display: flex;
  flex-direction: column;
  gap: 14px;
  text-align: left;
  transition: border-color var(--dur-micro) var(--ease-out), box-shadow var(--dur-micro) var(--ease-out);
}

.device-item:hover {
  border-color: var(--color-brand);
  box-shadow: var(--shadow-md);
}

.card-head {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 12px;
}

.card-identity {
  display: flex;
  align-items: center;
  gap: 10px;
  min-width: 0;
}

.agent-badge {
  width: 34px;
  height: 34px;
  border-radius: var(--radius-sm);
  background: var(--color-brand-soft);
  color: var(--color-brand);
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.device-item-title {
  margin: 0;
  font-size: 16px;
  font-weight: 700;
  color: var(--color-ink);
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.card-head-actions {
  display: flex;
  align-items: center;
  gap: 4px;
  flex-shrink: 0;
}

.icon-btn {
  width: 32px;
  height: 32px;
  border-radius: var(--radius-sm);
  border: 1px solid transparent;
  background: transparent;
  color: var(--color-ink-muted);
  display: inline-flex;
  align-items: center;
  justify-content: center;
}

.icon-btn:hover {
  background: var(--color-surface-subtle);
  color: var(--color-brand);
}

.icon-btn.danger:hover {
  background: var(--color-danger-soft);
  color: var(--color-danger);
}

.model-specs {
  margin: 0;
  padding: 12px;
  background: var(--color-surface-subtle);
  border-radius: var(--radius-sm);
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.spec-row {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 8px;
  font-size: 13px;
}

.spec-row dt {
  color: var(--color-ink-muted);
  font-weight: 500;
}

.spec-val {
  margin: 0;
  color: var(--color-ink);
  font-weight: 600;
  display: flex;
  align-items: center;
  gap: 6px;
  flex-wrap: wrap;
  justify-content: flex-end;
}

.voice-chip {
  font-size: 11px;
  padding: 2px 7px;
  border-radius: 4px;
  background: var(--color-accent-soft);
  color: var(--color-warning);
  font-weight: 700;
}

.card-actions {
  display: flex;
  flex-wrap: wrap;
  gap: 8px;
}

.settings-btn {
  border: 1px solid var(--color-border-strong);
  background: var(--color-surface);
  color: var(--color-ink-secondary);
  font-size: 12.5px;
  font-weight: 600;
  padding: 7px 12px;
  min-height: 34px;
  border-radius: var(--radius-sm);
  transition: background-color var(--dur-micro) var(--ease-out), border-color var(--dur-micro) var(--ease-out), color var(--dur-micro) var(--ease-out);
}

.settings-btn:hover:not(:disabled) {
  border-color: var(--color-brand);
  color: var(--color-brand);
  background: var(--color-brand-soft);
}

.settings-btn.primary-action {
  background: var(--color-brand);
  border-color: var(--color-brand);
  color: var(--color-ink-inverse);
}

.settings-btn.primary-action:hover {
  background: var(--color-brand-hover);
  border-color: var(--color-brand-hover);
  color: var(--color-ink-inverse);
}

.disabled-btn {
  opacity: 0.5;
  cursor: not-allowed;
}

.version-info {
  display: flex;
  justify-content: space-between;
  align-items: center;
  gap: 8px;
  padding-top: 10px;
  border-top: 1px solid var(--color-border);
  font-size: 12px;
  color: var(--color-ink-muted);
}

.tag-row {
  display: flex;
  gap: 6px;
  flex-wrap: wrap;
}

.agent-tag {
  background: var(--color-brand-soft);
  color: var(--color-brand);
  padding: 2px 8px;
  border-radius: 4px;
  font-weight: 600;
  font-size: 11px;
}
</style>
