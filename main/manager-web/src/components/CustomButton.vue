<template>
  <el-button
    :class="['custom-button', `custom-button--${type}`]"
    v-bind="$attrs"
    @click="$emit('click', $event)"
  >
    <slot />
  </el-button>
</template>

<script>
export default {
  name: 'CustomButton',
  props: {
    type: {
      type: String,
      default: 'default',
      validator: (val) => ['default', 'confirm', 'delete', 'add'].includes(val)
    }
  }
};
</script>

<style lang="scss" scoped>
.custom-button {
  width: fit-content;
  border-radius: var(--radius-sm);
  font-weight: 600;
  border: 1px solid transparent;
  transition: background-color var(--dur-micro) var(--ease-out), border-color var(--dur-micro) var(--ease-out), color var(--dur-micro) var(--ease-out);

  &.el-button--small {
    padding: 8px 14px;
    font-size: 13px;
  }
  &.el-button--medium {
    padding: 10px 18px;
    font-size: 14px;
  }
}

.custom-button--default {
  background-color: var(--color-surface);
  color: var(--color-brand);
  border-color: var(--color-border-strong);

  &:hover,
  &:focus-visible {
    background-color: var(--color-brand-soft);
    color: var(--color-brand);
    border-color: var(--color-brand);
  }

  &.is-disabled,
  &.is-disabled:hover {
    background-color: var(--color-surface-subtle);
    color: var(--color-ink-muted);
    border-color: var(--color-border);
    cursor: not-allowed;
  }
}

.custom-button--confirm {
  background-color: var(--color-brand);
  color: #FFFFFF;
  border-color: var(--color-brand);

  &:hover,
  &:focus-visible {
    background-color: var(--color-brand-hover);
    color: #FFFFFF;
    border-color: var(--color-brand-hover);
  }

  &.is-disabled,
  &.is-disabled:hover {
    background-color: #94A3B8;
    color: #FFFFFF;
    border-color: #94A3B8;
    cursor: not-allowed;
  }
}

.custom-button--delete {
  background-color: var(--color-danger);
  color: #FFFFFF;
  border-color: var(--color-danger);

  &:hover,
  &:focus-visible {
    background-color: #991B1B;
    color: #FFFFFF;
    border-color: #991B1B;
  }

  &.is-disabled,
  &.is-disabled:hover {
    background-color: #FCA5A5;
    color: #FFFFFF;
    border-color: #FCA5A5;
    cursor: not-allowed;
  }
}

.custom-button--add {
  background-color: var(--color-success);
  color: #FFFFFF;
  border-color: var(--color-success);

  &:hover,
  &:focus-visible {
    background-color: #065F46;
    color: #FFFFFF;
    border-color: #065F46;
  }

  &.is-disabled,
  &.is-disabled:hover {
    background-color: #6EE7B7;
    color: #064E3B;
    border-color: #6EE7B7;
    cursor: not-allowed;
  }
}
</style>
