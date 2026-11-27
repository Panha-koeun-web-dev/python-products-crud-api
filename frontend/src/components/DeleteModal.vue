<template>
  <div v-if="isOpen" class="modal-overlay" @click.self="close">
    <div class="modal-card">
      <div class="modal-header">
        <div class="delete-icon-badge">
          <Trash2 :size="22" />
        </div>
        <button class="btn-close" @click="close">
          <X :size="18" />
        </button>
      </div>

      <div class="modal-body">
        <h3 class="modal-title">Delete Product</h3>
        <p class="modal-message">
          Are you sure you want to delete
          <strong>"{{ product?.name }}"</strong>? This action cannot be undone.
        </p>
      </div>

      <div v-if="errorMessage" class="error-banner">
        <AlertCircle :size="16" />
        <span>{{ errorMessage }}</span>
      </div>

      <div class="modal-actions">
        <button type="button" class="btn btn-secondary" @click="close">
          Cancel
        </button>
        <button
          type="button"
          class="btn btn-danger"
          :disabled="loading"
          @click="handleDelete"
        >
          <span v-if="loading" class="spinner"></span>
          <span v-else>Yes, Delete Product</span>
        </button>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { Trash2, X, AlertCircle } from 'lucide-vue-next'
import api from '../api'

const props = defineProps({
  isOpen: {
    type: Boolean,
    default: false,
  },
  product: {
    type: Object,
    default: null,
  },
})

const emit = defineEmits(['close', 'deleted', 'notify'])

const loading = ref(false)
const errorMessage = ref('')

const close = () => {
  errorMessage.value = ''
  emit('close')
}

const handleDelete = async () => {
  if (!props.product) return
  loading.value = true
  errorMessage.value = ''
  try {
    await api.delete(`/products/${props.product.id}`)
    emit('notify', {
      type: 'success',
      message: `Product "${props.product.name}" deleted.`,
    })
    emit('deleted', props.product.id)
    close()
  } catch (err) {
    if (err.response?.status === 401) {
      errorMessage.value = 'You must be logged in to delete products.'
    } else {
      errorMessage.value = err.response?.data?.detail || 'Failed to delete product.'
    }
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.modal-overlay {
  position: fixed;
  inset: 0;
  background-color: rgba(15, 23, 42, 0.6);
  backdrop-filter: blur(4px);
  display: flex;
  align-items: center;
  justify-content: center;
  z-index: 1000;
  padding: 16px;
  animation: fadeIn 0.2s ease-out;
}

.modal-card {
  background-color: var(--bg-card);
  border-radius: var(--radius-lg);
  box-shadow: var(--shadow-xl);
  width: 100%;
  max-width: 420px;
  padding: 24px;
  border: 1px solid var(--border);
}

.modal-header {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
}

.delete-icon-badge {
  width: 44px;
  height: 44px;
  border-radius: 50%;
  background-color: var(--danger-light);
  color: var(--danger);
  display: flex;
  align-items: center;
  justify-content: center;
}

.btn-close {
  background: none;
  border: none;
  color: var(--text-muted);
  cursor: pointer;
  padding: 4px;
  border-radius: var(--radius-sm);
  display: flex;
}

.btn-close:hover {
  color: var(--text-main);
  background-color: #f1f5f9;
}

.modal-body {
  margin: 16px 0 20px 0;
}

.modal-title {
  font-size: 1.2rem;
  font-weight: 700;
  color: var(--text-main);
  margin-bottom: 8px;
}

.modal-message {
  font-size: 0.9rem;
  color: var(--text-muted);
  line-height: 1.45;
}

.error-banner {
  display: flex;
  align-items: center;
  gap: 8px;
  background-color: var(--danger-light);
  color: var(--danger-text);
  padding: 10px 14px;
  border-radius: var(--radius-sm);
  margin-bottom: 16px;
  font-size: 0.85rem;
  border: 1px solid #fecaca;
}

.modal-actions {
  display: flex;
  justify-content: flex-end;
  gap: 10px;
}

.btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  padding: 9px 16px;
  font-size: 0.875rem;
  font-weight: 600;
  border-radius: var(--radius-md);
  cursor: pointer;
  transition: var(--transition);
  border: 1px solid transparent;
}

.btn-secondary {
  background-color: #f1f5f9;
  color: var(--text-main);
}

.btn-secondary:hover {
  background-color: #e2e8f0;
}

.btn-danger {
  background-color: var(--danger);
  color: #ffffff;
}

.btn-danger:hover:not(:disabled) {
  background-color: var(--danger-hover);
}

.btn-danger:disabled {
  opacity: 0.65;
  cursor: not-allowed;
}
</style>

