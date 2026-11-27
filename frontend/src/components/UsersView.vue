<template>
  <div class="users-view">
    <div class="view-header">
      <div>
        <h2 class="view-title">User Accounts & Roles</h2>
        <p class="view-desc">Manage system users, view registration dates, and assign administrator privileges.</p>
      </div>
      <button class="btn btn-outline" @click="fetchUsers" title="Refresh">
        <RefreshCw :size="16" :class="{ 'spin-icon': loading }" />
        <span>Refresh Users</span>
      </button>
    </div>

    <!-- Admin Check Notice if not admin -->
    <div v-if="!isAdmin" class="admin-notice-card">
      <ShieldAlert :size="24" class="text-amber" />
      <div>
        <h4>Administrator Access Required</h4>
        <p>You must be signed in with an administrator account (e.g. <code>panha.koeun142007@gmail.com</code>) to view and manage users.</p>
      </div>
    </div>

    <!-- Users Table -->
    <div v-else class="table-container">
      <div v-if="loading && !users.length" class="loading-state">
        <div class="spinner spinner-primary"></div>
        <p>Loading user accounts...</p>
      </div>

      <table v-else class="users-table">
        <thead>
          <tr>
            <th style="width: 70px;">ID</th>
            <th>User</th>
            <th>Email</th>
            <th>Role</th>
            <th>Registered Date</th>
            <th style="width: 140px;" class="text-right">Actions</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="user in users" :key="user.id">
            <td class="cell-id">#{{ user.id }}</td>
            <td class="cell-user">
              <div class="user-cell-wrap">
                <div class="user-avatar-sm" :class="{ 'avatar-admin': user.role === 'admin' }">
                  {{ (user.full_name || user.username).charAt(0).toUpperCase() }}
                </div>
                <div class="user-names">
                  <span class="user-name-text">{{ user.full_name || user.username }}</span>
                  <span class="user-handle-text">@{{ user.username }}</span>
                </div>
              </div>
            </td>
            <td class="cell-email">{{ user.email }}</td>
            <td>
              <span class="role-badge" :class="user.role === 'admin' ? 'role-admin' : 'role-user'">
                {{ user.role.toUpperCase() }}
              </span>
            </td>
            <td class="cell-date">{{ formatDate(user.created_at) }}</td>
            <td class="text-right">
              <button
                class="btn-role-toggle"
                :disabled="updatingUserId === user.id || (user.id === currentUserId && user.role === 'admin')"
                @click="toggleRole(user)"
                :title="user.role === 'admin' ? 'Demote to standard user' : 'Promote to administrator'"
              >
                <span v-if="updatingUserId === user.id" class="spinner spinner-primary"></span>
                <span v-else>{{ user.role === 'admin' ? 'Make User' : 'Make Admin' }}</span>
              </button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script setup>
import { onMounted, ref, computed } from 'vue'
import { RefreshCw, ShieldAlert } from 'lucide-vue-next'
import api from '../api'

const props = defineProps({
  currentUser: {
    type: Object,
    default: null,
  },
})

const emit = defineEmits(['notify'])

const users = ref([])
const loading = ref(false)
const updatingUserId = ref(null)

const isAdmin = computed(() => props.currentUser?.role === 'admin')
const currentUserId = computed(() => props.currentUser?.id)

const fetchUsers = async () => {
  if (!isAdmin.value) return
  loading.value = true
  try {
    const res = await api.get('/users')
    users.value = res.data
  } catch (err) {
    emit('notify', {
      type: 'error',
      message: err.response?.data?.detail || 'Failed to fetch users list.',
    })
  } finally {
    loading.value = false
  }
}

const toggleRole = async (user) => {
  const newRole = user.role === 'admin' ? 'user' : 'admin'
  updatingUserId.value = user.id
  try {
    const res = await api.put(`/users/${user.id}/role`, { role: newRole })
    user.role = res.data.role
    emit('notify', {
      type: 'success',
      message: `User ${user.username} role updated to ${newRole.toUpperCase()}.`,
    })
  } catch (err) {
    emit('notify', {
      type: 'error',
      message: err.response?.data?.detail || 'Failed to update user role.',
    })
  } finally {
    updatingUserId.value = null
  }
}

const formatDate = (dateStr) => {
  if (!dateStr) return ''
  const d = new Date(dateStr)
  return d.toLocaleDateString(undefined, {
    month: 'short',
    day: 'numeric',
    year: 'numeric',
  })
}

onMounted(() => {
  if (isAdmin.value) {
    fetchUsers()
  }
})
</script>

<style scoped>
.users-view {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.view-header {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
}

.view-title {
  font-size: 1.35rem;
  font-weight: 700;
  color: var(--text-main);
}

.view-desc {
  font-size: 0.85rem;
  color: var(--text-muted);
}

.admin-notice-card {
  background-color: #fffbeb;
  border: 1px solid #fde68a;
  border-radius: var(--radius-lg);
  padding: 24px;
  display: flex;
  align-items: center;
  gap: 16px;
  color: #92400e;
}

.table-container {
  background-color: var(--bg-card);
  border: 1px solid var(--border);
  border-radius: var(--radius-lg);
  overflow-x: auto;
  box-shadow: var(--shadow-sm);
}

.users-table {
  width: 100%;
  border-collapse: collapse;
  text-align: left;
  font-size: 0.875rem;
}

.users-table th {
  background-color: #f8fafc;
  padding: 12px 18px;
  font-weight: 600;
  color: var(--text-muted);
  border-bottom: 1px solid var(--border);
}

.users-table td {
  padding: 14px 18px;
  border-bottom: 1px solid #f1f5f9;
  vertical-align: middle;
}

.user-cell-wrap {
  display: flex;
  align-items: center;
  gap: 10px;
}

.user-avatar-sm {
  width: 32px;
  height: 32px;
  border-radius: 50%;
  background: linear-gradient(135deg, #6366f1, #8b5cf6);
  color: #ffffff;
  font-weight: 700;
  font-size: 0.85rem;
  display: flex;
  align-items: center;
  justify-content: center;
}

.user-avatar-sm.avatar-admin {
  background: linear-gradient(135deg, #f59e0b, #ef4444);
}

.user-names {
  display: flex;
  flex-direction: column;
  line-height: 1.2;
}

.user-name-text {
  font-weight: 600;
  color: var(--text-main);
}

.user-handle-text {
  font-size: 0.75rem;
  color: var(--text-muted);
}

.role-badge {
  display: inline-block;
  padding: 3px 8px;
  border-radius: 999px;
  font-size: 0.72rem;
  font-weight: 700;
}

.role-admin {
  background-color: #fef3c7;
  color: #b45309;
  border: 1px solid #fde68a;
}

.role-user {
  background-color: #e2e8f0;
  color: #475569;
}

.btn-role-toggle {
  background-color: #ffffff;
  border: 1px solid var(--border);
  padding: 6px 12px;
  border-radius: var(--radius-sm);
  font-size: 0.78rem;
  font-weight: 600;
  color: var(--primary);
  cursor: pointer;
  transition: all 0.15s;
}

.btn-role-toggle:hover:not(:disabled) {
  background-color: var(--primary-light);
  border-color: #c7d2fe;
}

.btn-role-toggle:disabled {
  opacity: 0.5;
  cursor: not-allowed;
}

.btn {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  padding: 8px 14px;
  border-radius: var(--radius-md);
  font-size: 0.85rem;
  font-weight: 600;
  cursor: pointer;
}

.btn-outline {
  background: transparent;
  border: 1px solid var(--border);
  color: var(--text-main);
}

.btn-outline:hover {
  background: #f8fafc;
}

.loading-state {
  padding: 40px;
  text-align: center;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 10px;
}
</style>

