<template>
  <div class="settings-view">
    <div class="view-header">
      <div>
        <h2 class="view-title">System & Database Settings</h2>
        <p class="view-desc">Monitor PostgreSQL database status, connection pools, and API health.</p>
      </div>
      <button class="btn btn-outline" @click="checkHealth" title="Ping API">
        <RefreshCw :size="16" :class="{ 'spin-icon': checking }" />
        <span>Check Connection</span>
      </button>
    </div>

    <div class="settings-grid">
      <!-- Database Status Card -->
      <div class="setting-card">
        <div class="card-icon-header">
          <div class="service-icon db-icon">
            <Database :size="24" />
          </div>
          <div>
            <h3 class="card-headline">PostgreSQL Database</h3>
            <span class="status-indicator-tag" :class="isDbOnline ? 'tag-green' : 'tag-amber'">
              <span class="pulse-dot"></span>
              {{ isDbOnline ? 'Connected & Synced' : 'Connecting...' }}
            </span>
          </div>
        </div>

        <div class="detail-rows">
          <div class="detail-row">
            <span class="detail-label">Database Engine</span>
            <span class="detail-value">PostgreSQL 16 / psycopg 3</span>
          </div>
          <div class="detail-row">
            <span class="detail-label">Pool Pre-Ping</span>
            <span class="detail-value text-green">Enabled (Auto-Reconnect)</span>
          </div>
          <div class="detail-row">
            <span class="detail-label">Tables Managed</span>
            <span class="detail-value">products, users</span>
          </div>
          <div class="detail-row">
            <span class="detail-label">Image Storage</span>
            <span class="detail-value">Local Static Mount (/uploads)</span>
          </div>
        </div>
      </div>

      <!-- Admin Credentials & Security Card -->
      <div class="setting-card">
        <div class="card-icon-header">
          <div class="service-icon sec-icon">
            <ShieldCheck :size="24" />
          </div>
          <div>
            <h3 class="card-headline">Security & Authentication</h3>
            <span class="status-indicator-tag tag-green">
              <span class="pulse-dot"></span>
              Active (JWT HS256 + Bcrypt)
            </span>
          </div>
        </div>

        <div class="detail-rows">
          <div class="detail-row">
            <span class="detail-label">Primary Admin</span>
            <span class="detail-value font-mono">panha.koeun142007@gmail.com</span>
          </div>
          <div class="detail-row">
            <span class="detail-label">Token Expiry</span>
            <span class="detail-value">24 Hours (Bearer)</span>
          </div>
          <div class="detail-row">
            <span class="detail-label">Hashing Algorithm</span>
            <span class="detail-value">Bcrypt 5.0 (Gensalt)</span>
          </div>
          <div class="detail-row">
            <span class="detail-label">Product Deletion</span>
            <span class="detail-value text-amber">Admin Role Required</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue'
import { Database, ShieldCheck, RefreshCw } from 'lucide-vue-next'
import api from '../api'

const emit = defineEmits(['notify'])

const isDbOnline = ref(true)
const checking = ref(false)

const checkHealth = async () => {
  checking.value = true
  try {
    const res = await api.get('/health')
    isDbOnline.value = res.data.status === 'ok'
    emit('notify', {
      type: 'success',
      message: 'PostgreSQL database and FastAPI server connection verified!',
    })
  } catch (err) {
    isDbOnline.value = false
    emit('notify', {
      type: 'error',
      message: 'Could not reach backend health check.',
    })
  } finally {
    checking.value = false
  }
}

onMounted(() => {
  checkHealth()
})
</script>

<style scoped>
.settings-view {
  display: flex;
  flex-direction: column;
  gap: 24px;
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

.settings-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(360px, 1fr));
  gap: 20px;
}

.setting-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border);
  border-radius: var(--radius-lg);
  padding: 24px;
  box-shadow: var(--shadow-sm);
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.card-icon-header {
  display: flex;
  align-items: center;
  gap: 14px;
}

.service-icon {
  width: 48px;
  height: 48px;
  border-radius: 12px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.db-icon {
  background: #e0f2fe;
  color: #0284c7;
}

.sec-icon {
  background: #ede9fe;
  color: #7c3aed;
}

.card-headline {
  font-size: 1.1rem;
  font-weight: 700;
  color: var(--text-main);
}

.status-indicator-tag {
  display: inline-flex;
  align-items: center;
  gap: 6px;
  font-size: 0.72rem;
  font-weight: 600;
  padding: 2px 8px;
  border-radius: 999px;
  margin-top: 4px;
}

.tag-green {
  background-color: #dcfce7;
  color: #15803d;
}

.tag-amber {
  background-color: #fef3c7;
  color: #b45309;
}

.pulse-dot {
  width: 6px;
  height: 6px;
  border-radius: 50%;
  background: currentColor;
}

.detail-rows {
  display: flex;
  flex-direction: column;
  gap: 12px;
  border-top: 1px solid #f1f5f9;
  padding-top: 16px;
}

.detail-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  font-size: 0.85rem;
}

.detail-label {
  color: var(--text-muted);
}

.detail-value {
  font-weight: 600;
  color: var(--text-main);
}

.font-mono {
  font-family: monospace;
}

.text-green { color: #16a34a; }
.text-amber { color: #d97706; }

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
</style>

