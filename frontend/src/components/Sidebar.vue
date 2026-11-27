<template>
  <aside class="sidebar" :class="{ collapsed: isCollapsed }">
    <!-- Brand / Logo -->
    <div class="sidebar-header">
      <div class="brand-group">
        <div class="brand-icon-frame">
          <img src="/logo.jpg" alt="Logo" class="sidebar-logo-img" />
        </div>
        <div v-if="!isCollapsed" class="brand-info">
          <h2 class="brand-name">ProductHub</h2>
          <span class="brand-sub">Admin & Inventory</span>
        </div>
      </div>
      <button
        class="collapse-toggle"
        @click="toggleCollapse"
        :title="isCollapsed ? 'Expand Sidebar' : 'Collapse Sidebar'"
      >
        <ChevronLeft v-if="!isCollapsed" :size="16" />
        <ChevronRight v-else :size="16" />
      </button>
    </div>

    <!-- Navigation Menu -->
    <div class="sidebar-nav">
      <span v-if="!isCollapsed" class="nav-section-title">MAIN MENU</span>

      <nav class="nav-list">
        <!-- Products Navigation -->
        <button
          class="nav-item"
          :class="{ active: currentTab === 'products' }"
          @click="$emit('select-tab', 'products')"
          title="Products"
        >
          <Package :size="19" class="nav-icon" />
          <span v-if="!isCollapsed" class="nav-label">Products</span>
          <span v-if="!isCollapsed && productCount > 0" class="nav-badge">{{ productCount }}</span>
        </button>

        <!-- Analytics Overview -->
        <button
          class="nav-item"
          :class="{ active: currentTab === 'analytics' }"
          @click="$emit('select-tab', 'analytics')"
          title="Analytics"
        >
          <BarChart3 :size="19" class="nav-icon" />
          <span v-if="!isCollapsed" class="nav-label">Analytics</span>
        </button>

        <!-- Users Management (Admin) -->
        <button
          class="nav-item"
          :class="{ active: currentTab === 'users' }"
          @click="$emit('select-tab', 'users')"
          title="Users Management"
        >
          <Users :size="19" class="nav-icon" />
          <span v-if="!isCollapsed" class="nav-label">Users</span>
          <span v-if="!isCollapsed && isAdmin" class="nav-role-pill">Admin</span>
        </button>

        <!-- System & Database -->
        <button
          class="nav-item"
          :class="{ active: currentTab === 'settings' }"
          @click="$emit('select-tab', 'settings')"
          title="System Settings"
        >
          <Database :size="19" class="nav-icon" />
          <span v-if="!isCollapsed" class="nav-label">System & DB</span>
        </button>
      </nav>
    </div>

    <!-- Sidebar Footer / User Profile -->
    <div class="sidebar-footer">
      <div v-if="currentUser" class="user-profile-card">
        <div class="user-avatar" :class="{ 'avatar-admin': isAdmin }">
          {{ userInitial }}
        </div>
        <div v-if="!isCollapsed" class="user-details">
          <div class="user-name-line">
            <span class="user-name">{{ currentUser.full_name || currentUser.username }}</span>
            <span v-if="isAdmin" class="admin-chip">Admin</span>
          </div>
          <span class="user-email" :title="currentUser.email">{{ currentUser.email }}</span>
        </div>
        <button
          v-if="!isCollapsed"
          class="btn-logout"
          @click="$emit('logout')"
          title="Sign Out"
        >
          <LogOut :size="16" />
        </button>
      </div>

      <div v-else class="guest-card">
        <button
          class="btn-login-sidebar"
          @click="$emit('open-auth', 'login')"
        >
          <LogIn :size="18" />
          <span v-if="!isCollapsed">Sign In</span>
        </button>
      </div>
    </div>
  </aside>
</template>

<script setup>
import { computed, ref } from 'vue'
import {
  Boxes,
  Package,
  BarChart3,
  Users,
  Database,
  ChevronLeft,
  ChevronRight,
  LogOut,
  LogIn,
} from 'lucide-vue-next'

const props = defineProps({
  currentTab: {
    type: String,
    default: 'products',
  },
  currentUser: {
    type: Object,
    default: null,
  },
  productCount: {
    type: Number,
    default: 0,
  },
})

defineEmits(['select-tab', 'logout', 'open-auth'])

const isCollapsed = ref(false)

const toggleCollapse = () => {
  isCollapsed.value = !isCollapsed.value
}

const isAdmin = computed(() => props.currentUser?.role === 'admin')

const userInitial = computed(() => {
  if (!props.currentUser) return '?'
  const name = props.currentUser.full_name || props.currentUser.username
  return name.charAt(0).toUpperCase()
})
</script>

<style scoped>
.sidebar {
  width: 250px;
  background-color: #0f172a;
  color: #f8fafc;
  display: flex;
  flex-direction: column;
  transition: width 0.25s cubic-bezier(0.4, 0, 0.2, 1);
  position: sticky;
  top: 0;
  height: 100vh;
  z-index: 100;
  border-right: 1px solid #1e293b;
  flex-shrink: 0;
}

.sidebar.collapsed {
  width: 72px;
}

/* Header */
.sidebar-header {
  height: 64px;
  padding: 0 16px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  border-bottom: 1px solid #1e293b;
}

.brand-group {
  display: flex;
  align-items: center;
  gap: 12px;
  overflow: hidden;
}

.brand-icon-frame {
  width: 38px;
  height: 38px;
  border-radius: 10px;
  overflow: hidden;
  background: #ffffff;
  padding: 2px;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
  box-shadow: 0 4px 10px rgba(0, 0, 0, 0.3);
}

.sidebar-logo-img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  border-radius: 8px;
}

.brand-info {
  display: flex;
  flex-direction: column;
  line-height: 1.2;
}

.brand-name {
  font-size: 1.05rem;
  font-weight: 700;
  letter-spacing: -0.02em;
  color: #ffffff;
}

.brand-sub {
  font-size: 0.7rem;
  color: #94a3b8;
  font-weight: 500;
}

.collapse-toggle {
  background: #1e293b;
  border: none;
  color: #94a3b8;
  width: 26px;
  height: 26px;
  border-radius: 6px;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  transition: all 0.2s;
  flex-shrink: 0;
}

.collapse-toggle:hover {
  background: #334155;
  color: #ffffff;
}

/* Nav */
.sidebar-nav {
  flex: 1;
  padding: 20px 12px;
  overflow-y: auto;
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.nav-section-title {
  font-size: 0.68rem;
  font-weight: 700;
  color: #64748b;
  letter-spacing: 0.08em;
  padding: 0 10px;
}

.nav-list {
  display: flex;
  flex-direction: column;
  gap: 6px;
}

.nav-item {
  display: flex;
  align-items: center;
  gap: 12px;
  padding: 10px 14px;
  background: transparent;
  border: none;
  color: #94a3b8;
  font-size: 0.9rem;
  font-weight: 500;
  border-radius: 8px;
  cursor: pointer;
  width: 100%;
  text-align: left;
  transition: all 0.18s ease;
}

.nav-item:hover {
  background-color: #1e293b;
  color: #ffffff;
}

.nav-item.active {
  background: linear-gradient(135deg, rgba(79, 70, 229, 0.2), rgba(99, 102, 241, 0.3));
  color: #ffffff;
  border-left: 3px solid #6366f1;
}

.nav-icon {
  flex-shrink: 0;
}

.nav-item.active .nav-icon {
  color: #818cf8;
}

.nav-label {
  flex: 1;
}

.nav-badge {
  background-color: #334155;
  color: #cbd5e1;
  font-size: 0.72rem;
  font-weight: 600;
  padding: 2px 7px;
  border-radius: 999px;
}

.nav-role-pill {
  background-color: rgba(245, 158, 11, 0.2);
  color: #fbbf24;
  font-size: 0.65rem;
  font-weight: 700;
  text-transform: uppercase;
  padding: 2px 6px;
  border-radius: 999px;
}

/* Footer */
.sidebar-footer {
  padding: 14px 12px;
  border-top: 1px solid #1e293b;
  background-color: #0b1120;
}

.user-profile-card {
  display: flex;
  align-items: center;
  gap: 10px;
  overflow: hidden;
}

.user-avatar {
  width: 38px;
  height: 38px;
  border-radius: 50%;
  background: linear-gradient(135deg, #6366f1, #8b5cf6);
  color: #ffffff;
  font-weight: 700;
  font-size: 0.95rem;
  display: flex;
  align-items: center;
  justify-content: center;
  flex-shrink: 0;
}

.user-avatar.avatar-admin {
  background: linear-gradient(135deg, #f59e0b, #ef4444);
  box-shadow: 0 0 0 2px rgba(245, 158, 11, 0.4);
}

.user-details {
  flex: 1;
  min-width: 0;
  line-height: 1.25;
}

.user-name-line {
  display: flex;
  align-items: center;
  gap: 6px;
}

.user-name {
  font-size: 0.825rem;
  font-weight: 600;
  color: #ffffff;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.admin-chip {
  font-size: 0.62rem;
  font-weight: 700;
  text-transform: uppercase;
  background-color: #f59e0b;
  color: #000;
  padding: 1px 5px;
  border-radius: 4px;
}

.user-email {
  font-size: 0.7rem;
  color: #64748b;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
  display: block;
}

.btn-logout {
  background: none;
  border: none;
  color: #94a3b8;
  cursor: pointer;
  padding: 6px;
  border-radius: 6px;
  display: flex;
}

.btn-logout:hover {
  background-color: rgba(239, 68, 68, 0.2);
  color: #ef4444;
}

.btn-login-sidebar {
  width: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 8px;
  padding: 9px;
  background-color: #4f46e5;
  color: #ffffff;
  border: none;
  border-radius: 8px;
  font-size: 0.85rem;
  font-weight: 600;
  cursor: pointer;
  transition: background 0.2s;
}

.btn-login-sidebar:hover {
  background-color: #4338ca;
}

@media (max-width: 768px) {
  .sidebar {
    position: fixed;
    height: 100%;
    transform: translateX(-100%);
  }
  .sidebar.mobile-open {
    transform: translateX(0);
  }
}
</style>

