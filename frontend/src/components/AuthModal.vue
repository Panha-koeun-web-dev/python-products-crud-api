<template>
  <div v-if="isOpen" class="modal-overlay" @click.self="close">
    <div class="modal-card">
      <div class="modal-header">
        <div class="modal-title-group">
          <div class="auth-icon-badge">
            <Lock :size="20" />
          </div>
          <div>
            <h3 class="modal-title">{{ isRegister ? 'Create an Account' : 'Welcome Back' }}</h3>
            <p class="modal-subtitle">
              {{ isRegister ? 'Sign up to manage products and inventory' : 'Sign in to access your dashboard' }}
            </p>
          </div>
        </div>
        <button class="btn-close" @click="close">
          <X :size="18" />
        </button>
      </div>

      <!-- Tab Switcher -->
      <div class="auth-tabs">
        <button
          type="button"
          class="tab-btn"
          :class="{ active: !isRegister }"
          @click="switchTab(false)"
        >
          Sign In
        </button>
        <button
          type="button"
          class="tab-btn"
          :class="{ active: isRegister }"
          @click="switchTab(true)"
        >
          Sign Up
        </button>
      </div>

      <!-- Error alert -->
      <div v-if="errorMessage" class="error-banner">
        <AlertCircle :size="16" />
        <span>{{ errorMessage }}</span>
      </div>

      <!-- Sign In Form -->
      <form v-if="!isRegister" @submit.prevent="handleLogin" class="auth-form">
        <div class="form-group">
          <label class="form-label">Username or Email</label>
          <div class="input-wrapper">
            <User :size="16" class="input-icon" />
            <input
              v-model="loginForm.username"
              type="text"
              class="form-input has-icon"
              placeholder="e.g. johndoe or john@example.com"
              required
              autofocus
            />
          </div>
        </div>

        <div class="form-group">
          <label class="form-label">Password</label>
          <div class="input-wrapper">
            <Key :size="16" class="input-icon" />
            <input
              v-model="loginForm.password"
              :type="showPassword ? 'text' : 'password'"
              class="form-input has-icon has-toggle"
              placeholder="Enter your password"
              required
            />
            <button
              type="button"
              class="btn-toggle-pw"
              @click="showPassword = !showPassword"
              tabindex="-1"
            >
              <EyeOff v-if="showPassword" :size="16" />
              <Eye v-else :size="16" />
            </button>
          </div>
        </div>

        <button type="submit" class="btn btn-primary btn-block" :disabled="loading">
          <span v-if="loading" class="spinner"></span>
          <span v-else>Sign In</span>
        </button>
      </form>

      <!-- Sign Up Form -->
      <form v-else @submit.prevent="handleRegister" class="auth-form">
        <div class="form-group">
          <label class="form-label">Full Name <span class="text-optional">(Optional)</span></label>
          <div class="input-wrapper">
            <User :size="16" class="input-icon" />
            <input
              v-model="registerForm.full_name"
              type="text"
              class="form-input has-icon"
              placeholder="e.g. John Doe"
            />
          </div>
        </div>

        <div class="form-row">
          <div class="form-group">
            <label class="form-label">Username</label>
            <div class="input-wrapper">
              <AtSign :size="16" class="input-icon" />
              <input
                v-model="registerForm.username"
                type="text"
                class="form-input has-icon"
                placeholder="johndoe"
                required
                minlength="3"
              />
            </div>
          </div>

          <div class="form-group">
            <label class="form-label">Email Address</label>
            <div class="input-wrapper">
              <Mail :size="16" class="input-icon" />
              <input
                v-model="registerForm.email"
                type="email"
                class="form-input has-icon"
                placeholder="john@example.com"
                required
              />
            </div>
          </div>
        </div>

        <div class="form-group">
          <label class="form-label">Password</label>
          <div class="input-wrapper">
            <Key :size="16" class="input-icon" />
            <input
              v-model="registerForm.password"
              :type="showPassword ? 'text' : 'password'"
              class="form-input has-icon has-toggle"
              placeholder="At least 6 characters"
              required
              minlength="6"
            />
            <button
              type="button"
              class="btn-toggle-pw"
              @click="showPassword = !showPassword"
              tabindex="-1"
            >
              <EyeOff v-if="showPassword" :size="16" />
              <Eye v-else :size="16" />
            </button>
          </div>
        </div>

        <div class="form-group">
          <label class="form-label">Confirm Password</label>
          <div class="input-wrapper">
            <ShieldCheck :size="16" class="input-icon" />
            <input
              v-model="registerForm.confirm_password"
              :type="showPassword ? 'text' : 'password'"
              class="form-input has-icon"
              placeholder="Re-enter password"
              required
            />
          </div>
        </div>

        <button type="submit" class="btn btn-primary btn-block" :disabled="loading">
          <span v-if="loading" class="spinner"></span>
          <span v-else>Create Account</span>
        </button>
      </form>

      <div class="modal-footer-text">
        <span v-if="!isRegister">
          Don't have an account yet?
          <a href="#" @click.prevent="switchTab(true)">Sign up now</a>
        </span>
        <span v-else>
          Already have an account?
          <a href="#" @click.prevent="switchTab(false)">Sign in</a>
        </span>
      </div>
    </div>
  </div>
</template>

<script setup>
import { reactive, ref, watch } from 'vue'
import {
  Lock,
  X,
  User,
  Key,
  Eye,
  EyeOff,
  Mail,
  AtSign,
  AlertCircle,
  ShieldCheck,
} from 'lucide-vue-next'
import api from '../api'

const props = defineProps({
  isOpen: {
    type: Boolean,
    default: false,
  },
  initialMode: {
    type: String,
    default: 'login', // 'login' or 'register'
  },
})

const emit = defineEmits(['close', 'auth-success', 'notify'])

const isRegister = ref(props.initialMode === 'register')
const showPassword = ref(false)
const loading = ref(false)
const errorMessage = ref('')

watch(
  () => props.initialMode,
  (val) => {
    isRegister.value = val === 'register'
    errorMessage.value = ''
  }
)

watch(
  () => props.isOpen,
  (val) => {
    if (val) {
      errorMessage.value = ''
    }
  }
)

const loginForm = reactive({
  username: '',
  password: '',
})

const registerForm = reactive({
  full_name: '',
  username: '',
  email: '',
  password: '',
  confirm_password: '',
})

const switchTab = (toRegister) => {
  isRegister.value = toRegister
  errorMessage.value = ''
}

const close = () => {
  emit('close')
}

const handleLogin = async () => {
  errorMessage.value = ''
  loading.value = true
  try {
    const res = await api.post('/auth/login', {
      username: loginForm.username,
      password: loginForm.password,
    })
    const { access_token, user } = res.data
    localStorage.setItem('auth_token', access_token)
    localStorage.setItem('auth_user', JSON.stringify(user))

    emit('notify', {
      type: 'success',
      message: `Welcome back, ${user.full_name || user.username}!`,
    })
    emit('auth-success', { user, token: access_token })
    close()
  } catch (err) {
    errorMessage.value =
      err.response?.data?.detail || 'Login failed. Please check your credentials.'
  } finally {
    loading.value = false
  }
}

const handleRegister = async () => {
  errorMessage.value = ''
  if (registerForm.password !== registerForm.confirm_password) {
    errorMessage.value = 'Passwords do not match.'
    return
  }

  loading.value = true
  try {
    const res = await api.post('/auth/register', {
      username: registerForm.username,
      email: registerForm.email,
      password: registerForm.password,
      full_name: registerForm.full_name || null,
    })
    const { access_token, user } = res.data
    localStorage.setItem('auth_token', access_token)
    localStorage.setItem('auth_user', JSON.stringify(user))

    emit('notify', {
      type: 'success',
      message: `Account created successfully! Welcome, ${user.username}.`,
    })
    emit('auth-success', { user, token: access_token })
    close()
  } catch (err) {
    errorMessage.value =
      err.response?.data?.detail || 'Registration failed. Please try again.'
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
  max-width: 440px;
  padding: 28px;
  position: relative;
  border: 1px solid var(--border);
}

.modal-header {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  margin-bottom: 20px;
}

.modal-title-group {
  display: flex;
  align-items: center;
  gap: 12px;
}

.auth-icon-badge {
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

.auth-tabs {
  display: flex;
  background-color: #f1f5f9;
  padding: 4px;
  border-radius: var(--radius-md);
  margin-bottom: 20px;
}

.tab-btn {
  flex: 1;
  padding: 8px 12px;
  border: none;
  background: transparent;
  font-size: 0.875rem;
  font-weight: 600;
  color: var(--text-muted);
  cursor: pointer;
  border-radius: var(--radius-sm);
  transition: var(--transition);
}

.tab-btn.active {
  background-color: #ffffff;
  color: var(--primary);
  box-shadow: var(--shadow-sm);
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

.auth-form {
  display: flex;
  flex-direction: column;
  gap: 14px;
}

.form-row {
  display: flex;
  gap: 12px;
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
  padding: 10px 14px;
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

.form-input.has-toggle {
  padding-right: 40px;
}

.form-input:focus {
  outline: none;
  border-color: var(--border-focus);
  box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.15);
}

.btn-toggle-pw {
  position: absolute;
  right: 12px;
  background: none;
  border: none;
  color: var(--text-light);
  cursor: pointer;
  display: flex;
  align-items: center;
}

.btn-toggle-pw:hover {
  color: var(--text-main);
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

.btn-block {
  width: 100%;
  margin-top: 6px;
}

.modal-footer-text {
  margin-top: 18px;
  text-align: center;
  font-size: 0.85rem;
  color: var(--text-muted);
}

.modal-footer-text a {
  color: var(--primary);
  text-decoration: none;
  font-weight: 600;
}

.modal-footer-text a:hover {
  text-decoration: underline;
}
</style>

