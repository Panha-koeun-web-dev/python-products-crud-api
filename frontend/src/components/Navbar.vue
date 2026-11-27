<template>
  <header class="navbar">
    <div class="navbar-container">
      <div class="navbar-brand">
        <div class="brand-logo">
          <Boxes :size="24" />
        </div>
        <div class="brand-text">
          <h1 class="brand-title">ProductHub</h1>
          <span class="brand-tag">FastAPI & Vue.js</span>
        </div>
      </div>

      <div class="navbar-actions">
        <!-- Backend Status Pill -->
        <div class="status-pill" :class="{ online: isApiOnline, offline: !isApiOnline }">
          <span class="status-dot"></span>
          <span class="status-text">{{ isApiOnline ? 'API Connected' : 'Connecting...' }}</span>
        </div>

        <!-- User Logged In Profile -->
        <div v-if="currentUser" class="user-menu">
          <div class="user-avatar" :class="{ 'avatar-admin': currentUser.role === 'admin' }" :title="currentUser.email">
            {{ userInitial }}
          </div>
          <div class="user-info">
            <div class="user-name-row">
              <span class="user-name">{{ currentUser.full_name || currentUser.username }}</span>
              <span v-if="currentUser.role === 'admin'" class="admin-badge">Admin</span>
            </div>
            <span class="user-handle">{{ currentUser.email }}</span>
          </div>
          <button class="btn btn-outline-danger btn-sm" @click="handleLogout" title="Sign out">
            <LogOut :size="15" />
            <span class="hide-mobile">Sign Out</span>
          </button>
        </div>

        <!-- Guest Actions -->
        <div v-else class="auth-buttons">
          <button class="btn btn-outline btn-sm" @click="$emit('open-auth', 'login')">
            <LogIn :size="15" />
            <span>Sign In</span>
          </button>
          <button class="btn btn-primary btn-sm" @click="$emit('open-auth', 'register')">
            <UserPlus :size="15" />
            <span class="hide-mobile">Sign Up</span>
          </button>
        </div>
      </div>
    </div>
  </header>
</template>

<script setup>
import { computed } from 'vue'
import { Boxes, LogIn, LogOut, UserPlus } from 'lucide-vue-next'

const props = defineProps({
  currentUser: {
    type: Object,
    default: null,
  },
  isApiOnline: {
    type: Boolean,
    default: true,
  },
})

const emit = defineEmits(['open-auth', 'logout'])

const userInitial = computed(() => {
  if (!props.currentUser) return '?'
  const name = props.currentUser.full_name || props.currentUser.username
  return name.charAt(0).toUpperCase()
})

const handleLogout = () => {
  emit('logout')
}
</script>

<style scoped>
.navbar {
  background-color: #ffffff;
  border-bottom: 1px solid var(--border);
  position: sticky;
  top: 0;
  z-index: 50;
  box-shadow: var(--shadow-sm);
}

.navbar-container {
  max-width: 1200px;
  margin: 0 auto;
  padding: 14px 20px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
}

.navbar-brand {
  display: flex;
  align-items: center;
  gap: 12px;
}

.brand-logo {
  width: 40px;
  height: 40px;
  border-radius: var(--radius-md);
  background: linear-gradient(135deg, var(--primary) 0%, #6366f1 100%);
  color: #ffffff;
  display: flex;
  align-items: center;
  justify-content: center;
  box-shadow: 0 4px 10px rgba(79, 70, 229, 0.3);
}

.brand-title {
  font-size: 1.15rem;
  font-weight: 700;
  letter-spacing: -0.02em;
  color: var(--text-main);
  line-height: 1.2;
}

.brand-tag {
  font-size: 0.725rem;
  font-weight: 500;
  color: var(--text-muted);
}

.navbar-actions {
  display: flex;
  align-items: center;
  gap: 14px;
}

.status-pill {
  display: flex;
  align-items: center;
  gap: 6px;
  padding: 4px 10px;
  border-radius: var(--radius-full);
  font-size: 0.75rem;
  font-weight: 500;
}

.status-pill.online {
  background-color: var(--success-light);
  color: var(--success-text);
}

.status-pill.offline {
  background-color: var(--warning-light);
  color: var(--warning-text);
}

.status-dot {
  width: 7px;
  height: 7px;
  border-radius: 50%;
}

.status-pill.online .status-dot {
  background-color: var(--success);
  box-shadow: 0 0 0 2px rgba(16, 185, 129, 0.2);
}

.status-pill.offline .status-dot {
  background-color: var(--warning);
}

.user-menu {
  display: flex;
  align-items: center;
  gap: 10px;
  padding-left: 6px;
}

.user-avatar {
  width: 36px;
  height: 36px;
  border-radius: 50%;
  background: linear-gradient(135deg, #6366f1, #a855f7);
  color: #ffffff;
  font-weight: 700;
  font-size: 0.95rem;
  display: flex;
  align-items: center;
  justify-content: center;
}

.user-avatar.avatar-admin {
  background: linear-gradient(135deg, #f59e0b, #ef4444);
  box-shadow: 0 0 0 2px rgba(245, 158, 11, 0.3);
}

.user-info {
  display: flex;
  flex-direction: column;
  line-height: 1.2;
}

.user-name-row {
  display: flex;
  align-items: center;
  gap: 6px;
}

.user-name {
  font-size: 0.85rem;
  font-weight: 600;
  color: var(--text-main);
}

.admin-badge {
  font-size: 0.65rem;
  font-weight: 700;
  text-transform: uppercase;
  background-color: #fef3c7;
  color: #b45309;
  border: 1px solid #fde68a;
  padding: 1px 6px;
  border-radius: var(--radius-full);
}

.user-handle {
  font-size: 0.725rem;
  color: var(--text-muted);
}

.auth-buttons {
  display: flex;
  align-items: center;
  gap: 8px;
}

.btn {
  display: inline-flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  padding: 8px 14px;
  font-size: 0.85rem;
  font-weight: 600;
  border-radius: var(--radius-md);
  cursor: pointer;
  transition: var(--transition);
  border: 1px solid transparent;
}

.btn-sm {
  padding: 7px 12px;
  font-size: 0.8rem;
}

.btn-primary {
  background-color: var(--primary);
  color: #ffffff;
}

.btn-primary:hover {
  background-color: var(--primary-hover);
}

.btn-outline {
  background-color: transparent;
  border-color: var(--border);
  color: var(--text-main);
}

.btn-outline:hover {
  background-color: #f8fafc;
  border-color: #cbd5e1;
}

.btn-outline-danger {
  background-color: transparent;
  border-color: #fecaca;
  color: var(--danger);
}

.btn-outline-danger:hover {
  background-color: var(--danger-light);
  border-color: var(--danger);
}

@media (max-width: 640px) {
  .hide-mobile {
    display: none;
  }
  .user-info {
    display: none;
  }
}
</style>
