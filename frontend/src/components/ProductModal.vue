<template>
  <div v-if="isOpen" class="modal-overlay" @click.self="close">
    <div class="modal-card">
      <div class="modal-header">
        <div class="modal-title-group">
          <div class="product-icon-badge">
            <Package :size="20" />
          </div>
          <div>
            <h3 class="modal-title">{{ isEdit ? 'Edit Product' : 'Add New Product' }}</h3>
            <p class="modal-subtitle">
              {{ isEdit ? 'Update product details and media in your inventory' : 'Fill in the information and add an image to your product' }}
            </p>
          </div>
        </div>
        <button class="btn-close" @click="close">
          <X :size="18" />
        </button>
      </div>

      <!-- Error alert -->
      <div v-if="errorMessage" class="error-banner">
        <AlertCircle :size="16" />
        <span>{{ errorMessage }}</span>
      </div>

      <form @submit.prevent="handleSubmit" class="product-form">
        <!-- Image Section with 2 Options: Laptop Upload vs Image URL -->
        <div class="image-section">
          <div class="image-header-row">
            <label class="form-label">Product Image</label>

            <!-- 2-Option Toggle -->
            <div class="image-mode-toggle">
              <button
                type="button"
                class="mode-toggle-btn"
                :class="{ active: imageSourceMode === 'upload' }"
                @click="imageSourceMode = 'upload'"
              >
                <Laptop :size="14" />
                <span>Upload from Laptop</span>
              </button>
              <button
                type="button"
                class="mode-toggle-btn"
                :class="{ active: imageSourceMode === 'url' }"
                @click="imageSourceMode = 'url'"
              >
                <Link2 :size="14" />
                <span>Image URL</span>
              </button>
            </div>
          </div>

          <div class="image-panel-body">
            <!-- Image Preview Box -->
            <div class="preview-box">
              <img
                v-if="form.image_url"
                :src="form.image_url"
                alt="Product preview"
                class="preview-img"
              />
              <div v-else class="preview-placeholder">
                <ImageIcon :size="28" />
                <span>No image</span>
              </div>
              <button
                v-if="form.image_url"
                type="button"
                class="btn-remove-img"
                @click="clearImage"
                title="Remove image"
              >
                <X :size="13" />
              </button>
            </div>

            <!-- Option Controls -->
            <div class="image-control-area">
              <!-- OPTION 1: Upload from Laptop -->
              <div v-if="imageSourceMode === 'upload'" class="upload-mode-panel">
                <label for="laptop-file-upload" class="dropzone-label">
                  <input
                    type="file"
                    id="laptop-file-upload"
                    accept="image/png,image/jpeg,image/webp,image/gif"
                    @change="handleFileUpload"
                    class="hidden-file-input"
                    :disabled="uploadingImage"
                  />
                  <div class="dropzone-content">
                    <span v-if="uploadingImage" class="spinner spinner-primary"></span>
                    <UploadCloud v-else :size="24" class="dropzone-icon" />
                    <span class="dropzone-text">
                      {{ uploadingImage ? 'Uploading image from laptop...' : 'Choose image from laptop' }}
                    </span>
                    <span class="dropzone-hint">PNG, JPG, WEBP, or GIF (max 10MB)</span>
                  </div>
                </label>
                <div v-if="uploadedFileName" class="uploaded-file-tag">
                  <Check :size="13" />
                  <span>Uploaded: {{ uploadedFileName }}</span>
                </div>
              </div>

              <!-- OPTION 2: Image URL -->
              <div v-else class="url-mode-panel">
                <div class="input-wrapper">
                  <Link2 :size="15" class="input-icon" />
                  <input
                    v-model="form.image_url"
                    type="text"
                    class="form-input has-icon"
                    placeholder="Enter or paste image URL (e.g. https://...)"
                  />
                </div>
                <!-- Quick Presets -->
                <div class="preset-row">
                  <span class="preset-label">Quick samples:</span>
                  <button
                    type="button"
                    class="preset-pill"
                    @click="form.image_url = 'https://images.unsplash.com/photo-1505740420928-5e560c06d30e?w=500&auto=format&fit=crop&q=60'"
                  >
                    Headphones
                  </button>
                  <button
                    type="button"
                    class="preset-pill"
                    @click="form.image_url = 'https://images.unsplash.com/photo-1523275335684-37898b6baf30?w=500&auto=format&fit=crop&q=60'"
                  >
                    Watch
                  </button>
                  <button
                    type="button"
                    class="preset-pill"
                    @click="form.image_url = 'https://images.unsplash.com/photo-1517336714731-489689fd1ca8?w=500&auto=format&fit=crop&q=60'"
                  >
                    Laptop
                  </button>
                  <button
                    type="button"
                    class="preset-pill"
                    @click="form.image_url = 'https://images.unsplash.com/photo-1542291026-7eec264c27ff?w=500&auto=format&fit=crop&q=60'"
                  >
                    Sneakers
                  </button>
                </div>
              </div>
            </div>
          </div>
        </div>

        <div class="form-group">
          <label class="form-label">Product Name *</label>
          <div class="input-wrapper">
            <Tag :size="16" class="input-icon" />
            <input
              v-model="form.name"
              type="text"
              class="form-input has-icon"
              placeholder="e.g. Wireless Noise-Cancelling Headphones"
              required
              autofocus
            />
          </div>
        </div>

        <div class="form-row">
          <div class="form-group">
            <label class="form-label">Price ($) *</label>
            <div class="input-wrapper">
              <DollarSign :size="16" class="input-icon" />
              <input
                v-model="form.price"
                type="number"
                step="0.01"
                min="0.01"
                class="form-input has-icon"
                placeholder="49.99"
                required
              />
            </div>
          </div>

          <div class="form-group">
            <label class="form-label">Quantity / Stock *</label>
            <div class="input-wrapper">
              <Boxes :size="16" class="input-icon" />
              <input
                v-model="form.quantity"
                type="number"
                min="0"
                step="1"
                class="form-input has-icon"
                placeholder="100"
                required
              />
            </div>
          </div>
        </div>

        <div class="form-group">
          <label class="form-label">Description <span class="text-optional">(Optional)</span></label>
          <textarea
            v-model="form.description"
            class="form-textarea"
            rows="3"
            placeholder="Detailed features, specifications, or notes about this item..."
          ></textarea>
        </div>

        <div class="modal-actions">
          <button type="button" class="btn btn-secondary" @click="close">
            Cancel
          </button>
          <button type="submit" class="btn btn-primary" :disabled="loading || uploadingImage">
            <span v-if="loading" class="spinner"></span>
            <span v-else>{{ isEdit ? 'Save Changes' : 'Create Product' }}</span>
          </button>
        </div>
      </form>
    </div>
  </div>
</template>

<script setup>
import { reactive, ref, watch, computed } from 'vue'
import {
  Package,
  X,
  Tag,
  DollarSign,
  Boxes,
  AlertCircle,
  Image as ImageIcon,
  UploadCloud,
  Link2,
  Laptop,
  Check,
} from 'lucide-vue-next'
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

const emit = defineEmits(['close', 'saved', 'notify'])

const isEdit = computed(() => !!props.product && !!props.product.id)
const loading = ref(false)
const uploadingImage = ref(false)
const errorMessage = ref('')
const imageSourceMode = ref('upload') // 'upload' or 'url'
const uploadedFileName = ref('')

const form = reactive({
  name: '',
  price: '',
  quantity: 0,
  description: '',
  image_url: '',
})

watch(
  () => props.product,
  (val) => {
    if (val) {
      form.name = val.name || ''
      form.price = val.price != null ? val.price : ''
      form.quantity = val.quantity != null ? val.quantity : 0
      form.description = val.description || ''
      form.image_url = val.image_url || ''
      // if existing image starts with /uploads, default to upload tab, else url
      if (val.image_url && val.image_url.startsWith('http')) {
        imageSourceMode.value = 'url'
      } else {
        imageSourceMode.value = 'upload'
      }
    } else {
      form.name = ''
      form.price = ''
      form.quantity = 0
      form.description = ''
      form.image_url = ''
      imageSourceMode.value = 'upload'
    }
    uploadedFileName.value = ''
    errorMessage.value = ''
  },
  { immediate: true }
)

const close = () => {
  emit('close')
}

const clearImage = () => {
  form.image_url = ''
  uploadedFileName.value = ''
}

const handleFileUpload = async (e) => {
  const file = e.target.files?.[0]
  if (!file) return

  uploadingImage.value = true
  errorMessage.value = ''

  const formData = new FormData()
  formData.append('file', file)

  try {
    const res = await api.post('/upload', formData, {
      headers: {
        'Content-Type': 'multipart/form-data',
      },
    })
    form.image_url = res.data.image_url
    uploadedFileName.value = file.name
    emit('notify', {
      type: 'success',
      message: `Image "${file.name}" uploaded from laptop successfully!`,
    })
  } catch (err) {
    errorMessage.value =
      err.response?.data?.detail || 'Failed to upload image. Please try again.'
  } finally {
    uploadingImage.value = false
    e.target.value = ''
  }
}

const handleSubmit = async () => {
  errorMessage.value = ''
  loading.value = true

  const payload = {
    name: form.name.trim(),
    price: parseFloat(form.price),
    quantity: parseInt(form.quantity, 10),
    description: form.description ? form.description.trim() : null,
    image_url: form.image_url ? form.image_url.trim() : null,
  }

  try {
    if (isEdit.value) {
      const res = await api.put(`/products/${props.product.id}`, payload)
      emit('notify', {
        type: 'success',
        message: `Product "${res.data.name}" updated successfully!`,
      })
      emit('saved', res.data)
    } else {
      const res = await api.post('/products', payload)
      emit('notify', {
        type: 'success',
        message: `Product "${res.data.name}" created successfully!`,
      })
      emit('saved', res.data)
    }
    close()
  } catch (err) {
    if (err.response?.status === 401) {
      errorMessage.value = 'You must be logged in to manage products.'
    } else {
      errorMessage.value =
        err.response?.data?.detail || 'Failed to save product. Check the inputs.'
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
  background-color: rgba(15, 23, 42, 0.65);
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
  max-width: 580px;
  max-height: 90vh;
  overflow-y: auto;
  padding: 26px;
  position: relative;
  border: 1px solid var(--border);
}

.modal-header {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  margin-bottom: 18px;
}

.modal-title-group {
  display: flex;
  align-items: center;
  gap: 12px;
}

.product-icon-badge {
  width: 40px;
  height: 40px;
  border-radius: var(--radius-md);
  background-color: var(--primary-light);
  color: var(--primary);
  display: flex;
  align-items: center;
  justify-content: center;
}

.modal-title {
  font-size: 1.25rem;
  font-weight: 700;
  color: var(--text-main);
}

.modal-subtitle {
  font-size: 0.85rem;
  color: var(--text-muted);
  margin-top: 2px;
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

.product-form {
  display: flex;
  flex-direction: column;
  gap: 16px;
}

/* Image Section with 2 Options */
.image-section {
  display: flex;
  flex-direction: column;
  gap: 10px;
  background: #f8fafc;
  padding: 14px 16px;
  border-radius: var(--radius-md);
  border: 1px solid #e2e8f0;
}

.image-header-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
}

.image-mode-toggle {
  display: flex;
  background: #e2e8f0;
  padding: 3px;
  border-radius: 8px;
  gap: 2px;
}

.mode-toggle-btn {
  display: flex;
  align-items: center;
  gap: 6px;
  padding: 5px 10px;
  font-size: 0.75rem;
  font-weight: 600;
  border: none;
  background: transparent;
  color: #64748b;
  border-radius: 6px;
  cursor: pointer;
  transition: all 0.15s;
}

.mode-toggle-btn.active {
  background: #ffffff;
  color: var(--primary);
  box-shadow: 0 1px 3px rgba(0, 0, 0, 0.1);
}

.image-panel-body {
  display: flex;
  gap: 14px;
  align-items: center;
}

.preview-box {
  width: 100px;
  height: 100px;
  border-radius: 8px;
  background: #ffffff;
  border: 1px solid #e2e8f0;
  position: relative;
  overflow: hidden;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.preview-img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.preview-placeholder {
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 4px;
  color: #94a3b8;
  font-size: 0.7rem;
  text-align: center;
}

.btn-remove-img {
  position: absolute;
  top: 4px;
  right: 4px;
  background: rgba(15, 23, 42, 0.75);
  color: #ffffff;
  border: none;
  border-radius: 50%;
  width: 20px;
  height: 20px;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
}

.btn-remove-img:hover {
  background: #ef4444;
}

.image-control-area {
  flex: 1;
  min-width: 0;
}

.upload-mode-panel {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.hidden-file-input {
  display: none;
}

.dropzone-label {
  display: block;
  cursor: pointer;
}

.dropzone-content {
  border: 1px dashed #cbd5e1;
  background: #ffffff;
  border-radius: 8px;
  padding: 14px 12px;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 4px;
  transition: all 0.2s;
}

.dropzone-content:hover {
  border-color: var(--primary);
  background: var(--primary-light);
}

.dropzone-icon {
  color: var(--primary);
}

.dropzone-text {
  font-size: 0.825rem;
  font-weight: 600;
  color: var(--text-main);
}

.dropzone-hint {
  font-size: 0.7rem;
  color: var(--text-muted);
}

.uploaded-file-tag {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  font-size: 0.75rem;
  font-weight: 600;
  color: var(--success-text);
  background: var(--success-light);
  padding: 3px 8px;
  border-radius: 6px;
  border: 1px solid #a7f3d0;
}

.url-mode-panel {
  display: flex;
  flex-direction: column;
  gap: 8px;
}

.preset-row {
  display: flex;
  align-items: center;
  gap: 6px;
  flex-wrap: wrap;
}

.preset-label {
  font-size: 0.75rem;
  color: var(--text-muted);
}

.preset-pill {
  font-size: 0.72rem;
  background: #ffffff;
  border: 1px solid #e2e8f0;
  border-radius: 999px;
  padding: 2px 8px;
  color: #475569;
  cursor: pointer;
  transition: all 0.15s;
}

.preset-pill:hover {
  background: var(--primary-light);
  color: var(--primary);
  border-color: #c7d2fe;
}

.form-row {
  display: flex;
  gap: 14px;
}

.form-row .form-group {
  flex: 1;
}

.form-group {
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.form-label {
  font-size: 0.825rem;
  font-weight: 600;
  color: var(--text-main);
}

.text-optional {
  font-weight: 400;
  color: var(--text-muted);
}

.input-wrapper {
  position: relative;
  display: flex;
  align-items: center;
}

.input-icon {
  position: absolute;
  left: 12px;
  color: var(--text-light);
  pointer-events: none;
}

.form-input {
  width: 100%;
  padding: 9px 12px;
  font-size: 0.9rem;
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  background-color: var(--bg-input);
  color: var(--text-main);
  transition: var(--transition);
}

.form-input.has-icon {
  padding-left: 38px;
}

.form-input:focus,
.form-textarea:focus {
  outline: none;
  border-color: var(--border-focus);
  box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.15);
}

.form-textarea {
  width: 100%;
  padding: 10px 14px;
  font-size: 0.9rem;
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  background-color: var(--bg-input);
  color: var(--text-main);
  resize: vertical;
  min-height: 80px;
  transition: var(--transition);
}

.modal-actions {
  display: flex;
  justify-content: flex-end;
  gap: 10px;
  margin-top: 6px;
}

.btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  padding: 10px 18px;
  font-size: 0.9rem;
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

.btn-primary {
  background-color: var(--primary);
  color: #ffffff;
}

.btn-primary:hover:not(:disabled) {
  background-color: var(--primary-hover);
}

.btn-primary:disabled {
  opacity: 0.65;
  cursor: not-allowed;
}
</style>
