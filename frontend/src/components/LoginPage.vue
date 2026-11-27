<template>
  <div class="login-page-container">
    <div class="login-wrapper">
      <!-- Brand Logo & Header -->
      <div class="login-header">
        <div class="brand-logo-frame">
          <img src="/logo.jpg" alt="Products & Inventory Logo" class="login-logo-img" />
        </div>
        <h1 class="brand-title">ProductHub</h1>
        <p class="brand-subtitle">Products & Inventory Management System</p>
      </div>

      <!-- Auth Card -->
      <div class="auth-card">
        <!-- Switcher Tabs -->
        <div class="auth-tabs">
          <button
            type="button"
            class="tab-btn"
            :class="{ active: activeTab === 'login' }"
            @click="switchTab('login')"
          >
            Sign In
          </button>
          <button
            type="button"
            class="tab-btn"
            :class="{ active: activeTab === 'register' }"
            @click="switchTab('register')"
          >
            Sign Up
          </button>
        </div>

        <!-- Error Banner -->
        <div v-if="errorMessage" class="error-banner">
          <AlertCircle :size="16" class="flex-shrink-0" />
          <span>{{ errorMessage }}</span>
        </div>

        <!-- Success Banner -->
        <div v-if="successMessage" class="success-banner">
          <CheckCircle2 :size="16" class="flex-shrink-0" />
          <span>{{ successMessage }}</span>
        </div>

        <!-- Sign In Form -->
        <form v-if="activeTab === 'login'" @submit.prevent="handleLogin" class="auth-form">
          <div class="form-group">
            <label class="form-label">Email or Username</label>
            <div class="input-wrapper">
              <Mail :size="16" class="input-icon" />
              <input
                v-model="loginForm.username"
                type="text"
                class="form-input has-icon"
                placeholder="Enter your email or username"
                required
                autofocus
              />
            </div>
          </div>

          <div class="form-group">
            <label class="form-label">Password</label>
            <div class="input-wrapper">
              <Lock :size="16" class="input-icon" />
              <input
                v-model="loginForm.password"
                :type="showPassword ? 'text' : 'password'"
                class="form-input has-icon has-toggle"
                placeholder="Enter password"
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
            <span v-else>Sign In to Account</span>
          </button>
        </form>

        <!-- Sign Up (Register) Form -->
        <form v-else @submit.prevent="handleRegister" class="auth-form">
          <div class="form-group">
            <label class="form-label">Full Name <span class="optional-text">(Optional)</span></label>
            <div class="input-wrapper">
              <User :size="16" class="input-icon" />
              <input
                v-model="registerForm.full_name"
                type="text"
                class="form-input has-icon"
                placeholder="e.g. Panha Koeun"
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
                  placeholder="panha"
                  required
                  minlength="3"
                />
              </div>
            </div>

            <div class="form-group">
              <label class="form-label">Email</label>
              <div class="input-wrapper">
                <Mail :size="16" class="input-icon" />
                <input
                  v-model="registerForm.email"
                  type="email"
                  class="form-input has-icon"
                  placeholder="panha@example.com"
                  required
                />
              </div>
            </div>
          </div>

          <div class="form-group">
            <label class="form-label">Password</label>
            <div class="input-wrapper">
              <Lock :size="16" class="input-icon" />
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
            <span v-else>Create Account & Sign In</span>
          </button>
        </form>

        <!-- Footer Notice -->
        <div class="auth-footer-note">
          <Database :size="14" class="db-foot-icon" />
          <span>Connected to PostgreSQL Database</span>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { reactive, ref } from 'vue'
import {
  Mail,
  Lock,
  User,
  AtSign,
  Eye,
  EyeOff,
  AlertCircle,
  CheckCircle2,
  Database,
  ShieldCheck,
} from 'lucide-vue-next'
import api from '../api'

const emit = defineEmits(['auth-success', 'notify'])

const activeTab = ref('login') // 'login' or 'register'
const showPassword = ref(false)
const loading = ref(false)
const errorMessage = ref('')
const successMessage = ref('')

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

const switchTab = (tab) => {
  activeTab.value = tab
  errorMessage.value = ''
  successMessage.value = ''
}

const handleLogin = async () => {
  errorMessage.value = ''
  loading.value = true
  try {
    const res = await api.post('/auth/login', {
      username: loginForm.username.trim(),
      password: loginForm.password,
    })
    const { access_token, user } = res.data
    localStorage.setItem('auth_token', access_token)
    localStorage.setItem('auth_user', JSON.stringify(user))

    emit('notify', {
      type: 'success',
      message: `Welcome, ${user.full_name || user.username}!`,
    })
    emit('auth-success', { user, token: access_token })
  } catch (err) {
    errorMessage.value =
      err.response?.data?.detail || 'Invalid username/email or password.'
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
      username: registerForm.username.trim(),
      email: registerForm.email.trim(),
      password: registerForm.password,
      full_name: registerForm.full_name ? registerForm.full_name.trim() : null,
    })
    const { access_token, user } = res.data
    localStorage.setItem('auth_token', access_token)
    localStorage.setItem('auth_user', JSON.stringify(user))

    emit('notify', {
      type: 'success',
      message: `Account created successfully! Welcome, ${user.username}.`,
    })
    emit('auth-success', { user, token: access_token })
  } catch (err) {
    errorMessage.value =
      err.response?.data?.detail || 'Registration failed. Please check inputs.'
  } finally {
    loading.value = false
  }
}
</script>

<style scoped>
.login-page-container {
  min-height: 100vh;
  display: flex;
  align-items: center;
  justify-content: center;
  background: radial-gradient(circle at 50% 10%, #1e1b4b 0%, #0f172a 60%, #020617 100%);
  padding: 24px;
  position: relative;
  overflow: hidden;
}

.login-wrapper {
  width: 100%;
  max-width: 440px;
  display: flex;
  flex-direction: column;
  gap: 20px;
  animation: fadeIn 0.3s ease-out;
  z-index: 10;
}

/* Header with New Logo */
.login-header {
  text-align: center;
  display: flex;
  flex-direction: column;
  align-items: center;
}

.brand-logo-frame {
  width: 90px;
  height: 90px;
  border-radius: 20px;
  overflow: hidden;
  background: #ffffff;
  padding: 4px;
  box-shadow: 0 12px 30px rgba(0, 0, 0, 0.45), 0 0 0 1px rgba(255, 255, 255, 0.1);
  margin-bottom: 14px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.login-logo-img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  border-radius: 16px;
}

.brand-title {
  font-size: 1.75rem;
  font-weight: 800;
  color: #ffffff;
  letter-spacing: -0.03em;
}

.brand-subtitle {
  font-size: 0.875rem;
  color: #94a3b8;
  margin-top: 4px;
}

/* Auth Card */
.auth-card {
  background: #ffffff;
  border-radius: var(--radius-lg);
  box-shadow: 0 20px 40px rgba(0, 0, 0, 0.4);
  padding: 28px;
  display: flex;
  flex-direction: column;
  gap: 18px;
}

.auth-tabs {
  display: flex;
  background-color: #f1f5f9;
  padding: 4px;
  border-radius: var(--radius-md);
}

.tab-btn {
  flex: 1;
  padding: 9px;
  border: none;
  background: transparent;
  font-size: 0.875rem;
  font-weight: 600;
  color: var(--text-muted);
  cursor: pointer;
  border-radius: var(--radius-sm);
  transition: all 0.15s;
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
  font-size: 0.825rem;
  border: 1px solid #fecaca;
}

.success-banner {
  display: flex;
  align-items: center;
  gap: 8px;
  background-color: var(--success-light);
  color: var(--success-text);
  padding: 10px 14px;
  border-radius: var(--radius-sm);
  font-size: 0.825rem;
  border: 1px solid #a7f3d0;
}

.auth-form {
  display: flex;
  flex-direction: column;
  gap: 16px;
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

.optional-text {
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
  padding-right: 38px;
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

.btn-block {
  width: 100%;
  padding: 11px;
  font-size: 0.925rem;
  margin-top: 4px;
}

.auth-footer-note {
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  font-size: 0.75rem;
  color: var(--text-muted);
  border-top: 1px solid #f1f5f9;
  padding-top: 14px;
}

.db-foot-icon {
  color: #10b981;
}
</style>
