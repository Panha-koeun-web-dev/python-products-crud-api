<template>
  <div class="toast-container" v-if="toasts.length">
    <div
      v-for="toast in toasts"
      :key="toast.id"
      class="toast-item"
      :class="`toast-${toast.type}`"
    >
      <div class="toast-icon">
        <span v-if="toast.type === 'success'">✓</span>
        <span v-else-if="toast.type === 'error'">✕</span>
        <span v-else>ℹ</span>
      </div>
      <div class="toast-message">{{ toast.message }}</div>
      <button class="toast-close" @click="removeToast(toast.id)">×</button>
    </div>
  </div>
</template>

<script setup>
defineProps({
  toasts: {
    type: Array,
    default: () => [],
  },
})

const emit = defineEmits(['close'])

const removeToast = (id) => {
  emit('close', id)
}
</script>

<style scoped>
.toast-container {
  position: fixed;
  bottom: 24px;
  right: 24px;
  display: flex;
  flex-direction: column;
  gap: 10px;
  z-index: 9999;
  max-width: 380px;
}

.toast-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 12px 16px;
  border-radius: var(--radius-md);
  box-shadow: var(--shadow-lg);
  font-size: 0.9rem;
  font-weight: 500;
  animation: slideDown 0.25s ease-out;
}

.toast-success {
  background-color: var(--success-light);
  color: var(--success-text);
  border: 1px solid #a7f3d0;
}

.toast-error {
  background-color: var(--danger-light);
  color: var(--danger-text);
  border: 1px solid #fecaca;
}

.toast-info {
  background-color: var(--primary-light);
  color: var(--primary-text);
  border: 1px solid #c7d2fe;
}

.toast-icon {
  display: flex;
  align-items: center;
  justify-content: center;
  font-weight: bold;
  font-size: 1rem;
}

.toast-message {
  flex: 1;
}

.toast-close {
  background: none;
  border: none;
  font-size: 1.2rem;
  line-height: 1;
  color: inherit;
  opacity: 0.6;
  cursor: pointer;
}

.toast-close:hover {
  opacity: 1;
}
</style>

