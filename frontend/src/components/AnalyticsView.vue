<template>
  <div class="analytics-view">
    <div class="view-header">
      <div>
        <h2 class="view-title">Inventory Analytics & Metrics</h2>
        <p class="view-desc">Real-time health, stock distribution, and valuation breakdown.</p>
      </div>
    </div>

    <!-- 4 KPI Cards -->
    <div class="kpi-grid">
      <div class="kpi-card">
        <div class="kpi-top">
          <span class="kpi-title">Total Products</span>
          <div class="kpi-icon-wrap kpi-blue">
            <Package :size="20" />
          </div>
        </div>
        <div class="kpi-value">{{ products.length }}</div>
        <div class="kpi-sub">Active catalog SKUs</div>
      </div>

      <div class="kpi-card">
        <div class="kpi-top">
          <span class="kpi-title">Total Units in Stock</span>
          <div class="kpi-icon-wrap kpi-green">
            <Boxes :size="20" />
          </div>
        </div>
        <div class="kpi-value">{{ totalUnits.toLocaleString() }}</div>
        <div class="kpi-sub">Physical items ready for sale</div>
      </div>

      <div class="kpi-card">
        <div class="kpi-top">
          <span class="kpi-title">Inventory Valuation</span>
          <div class="kpi-icon-wrap kpi-indigo">
            <DollarSign :size="20" />
          </div>
        </div>
        <div class="kpi-value">${{ totalValuation.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 }) }}</div>
        <div class="kpi-sub">Gross inventory value</div>
      </div>

      <div class="kpi-card">
        <div class="kpi-top">
          <span class="kpi-title">Stock Health</span>
          <div class="kpi-icon-wrap" :class="lowStockCount > 0 ? 'kpi-amber' : 'kpi-green'">
            <AlertTriangle :size="20" />
          </div>
        </div>
        <div class="kpi-value">{{ lowStockCount }}</div>
        <div class="kpi-sub">{{ lowStockCount > 0 ? 'Items require restocking' : 'All items well-stocked' }}</div>
      </div>
    </div>

    <!-- Charts / Breakdown Panels -->
    <div class="panels-grid">
      <!-- Stock Distribution Panel -->
      <div class="panel-card">
        <h3 class="panel-title">Stock Status Breakdown</h3>
        <div class="breakdown-list">
          <div class="breakdown-row">
            <div class="row-label">
              <span class="dot dot-green"></span>
              <span>Healthy Stock (> 5 units)</span>
            </div>
            <span class="row-val font-semibold">{{ inStockCount }} items ({{ getPercent(inStockCount) }}%)</span>
          </div>
          <div class="progress-bar-bg">
            <div class="progress-bar-fill fill-green" :style="{ width: `${getPercent(inStockCount)}%` }"></div>
          </div>

          <div class="breakdown-row">
            <div class="row-label">
              <span class="dot dot-amber"></span>
              <span>Low Stock (1 - 5 units)</span>
            </div>
            <span class="row-val font-semibold">{{ lowStockOnlyCount }} items ({{ getPercent(lowStockOnlyCount) }}%)</span>
          </div>
          <div class="progress-bar-bg">
            <div class="progress-bar-fill fill-amber" :style="{ width: `${getPercent(lowStockOnlyCount)}%` }"></div>
          </div>

          <div class="breakdown-row">
            <div class="row-label">
              <span class="dot dot-red"></span>
              <span>Out of Stock (0 units)</span>
            </div>
            <span class="row-val font-semibold">{{ outOfStockCount }} items ({{ getPercent(outOfStockCount) }}%)</span>
          </div>
          <div class="progress-bar-bg">
            <div class="progress-bar-fill fill-red" :style="{ width: `${getPercent(outOfStockCount)}%` }"></div>
          </div>
        </div>
      </div>

      <!-- Top Value Products -->
      <div class="panel-card">
        <h3 class="panel-title">Top Value Items (Price × Quantity)</h3>
        <div class="top-items-list">
          <div
            v-for="(item, idx) in topValueProducts"
            :key="item.id"
            class="top-item-row"
          >
            <div class="top-item-left">
              <span class="top-rank">#{{ idx + 1 }}</span>
              <img
                v-if="item.image_url"
                :src="item.image_url"
                class="top-thumb"
              />
              <div v-else class="top-thumb-placeholder">
                <Package :size="14" />
              </div>
              <div class="top-item-info">
                <span class="top-item-name">{{ item.name }}</span>
                <span class="top-item-meta">{{ item.quantity }} units @ ${{ Number(item.price).toFixed(2) }}</span>
              </div>
            </div>
            <span class="top-item-total font-semibold">
              ${{ (Number(item.price) * Number(item.quantity)).toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 }) }}
            </span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { computed } from 'vue'
import { Package, Boxes, DollarSign, AlertTriangle } from 'lucide-vue-next'

const props = defineProps({
  products: {
    type: Array,
    default: () => [],
  },
})

const totalUnits = computed(() => {
  return props.products.reduce((acc, p) => acc + (Number(p.quantity) || 0), 0)
})

const totalValuation = computed(() => {
  return props.products.reduce(
    (acc, p) => acc + (Number(p.price) || 0) * (Number(p.quantity) || 0),
    0
  )
})

const inStockCount = computed(() => {
  return props.products.filter((p) => Number(p.quantity) > 5).length
})

const lowStockOnlyCount = computed(() => {
  return props.products.filter((p) => Number(p.quantity) >= 1 && Number(p.quantity) <= 5).length
})

const outOfStockCount = computed(() => {
  return props.products.filter((p) => Number(p.quantity) === 0).length
})

const lowStockCount = computed(() => {
  return props.products.filter((p) => Number(p.quantity) <= 5).length
})

const getPercent = (count) => {
  if (!props.products.length) return 0
  return Math.round((count / props.products.length) * 100)
}

const topValueProducts = computed(() => {
  return [...props.products]
    .sort((a, b) => Number(b.price) * Number(b.quantity) - Number(a.price) * Number(a.quantity))
    .slice(0, 5)
})
</script>

<style scoped>
.analytics-view {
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

.kpi-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(220px, 1fr));
  gap: 16px;
}

.kpi-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border);
  border-radius: var(--radius-lg);
  padding: 20px;
  box-shadow: var(--shadow-sm);
}

.kpi-top {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 8px;
}

.kpi-title {
  font-size: 0.8rem;
  font-weight: 600;
  color: var(--text-muted);
}

.kpi-icon-wrap {
  width: 36px;
  height: 36px;
  border-radius: 8px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.kpi-blue { background: #e0f2fe; color: #0284c7; }
.kpi-green { background: #dcfce7; color: #16a34a; }
.kpi-indigo { background: #ede9fe; color: #7c3aed; }
.kpi-amber { background: #fef3c7; color: #d97706; }

.kpi-value {
  font-size: 1.65rem;
  font-weight: 700;
  color: var(--text-main);
  letter-spacing: -0.02em;
}

.kpi-sub {
  font-size: 0.75rem;
  color: var(--text-light);
  margin-top: 4px;
}

.panels-grid {
  display: grid;
  grid-template-columns: repeat(auto-fit, minmax(360px, 1fr));
  gap: 20px;
}

.panel-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border);
  border-radius: var(--radius-lg);
  padding: 22px;
  box-shadow: var(--shadow-sm);
  display: flex;
  flex-direction: column;
  gap: 16px;
}

.panel-title {
  font-size: 1.05rem;
  font-weight: 700;
  color: var(--text-main);
}

.breakdown-list {
  display: flex;
  flex-direction: column;
  gap: 12px;
}

.breakdown-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  font-size: 0.85rem;
}

.row-label {
  display: flex;
  align-items: center;
  gap: 8px;
  color: var(--text-main);
}

.dot {
  width: 8px;
  height: 8px;
  border-radius: 50%;
}

.dot-green { background: #10b981; }
.dot-amber { background: #f59e0b; }
.dot-red { background: #ef4444; }

.progress-bar-bg {
  width: 100%;
  height: 7px;
  background-color: #f1f5f9;
  border-radius: 999px;
  overflow: hidden;
}

.progress-bar-fill {
  height: 100%;
  border-radius: 999px;
  transition: width 0.4s ease;
}

.fill-green { background-color: #10b981; }
.fill-amber { background-color: #f59e0b; }
.fill-red { background-color: #ef4444; }

.top-items-list {
  display: flex;
  flex-direction: column;
  gap: 10px;
}

.top-item-row {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 8px 0;
  border-bottom: 1px solid #f1f5f9;
}

.top-item-row:last-child {
  border-bottom: none;
}

.top-item-left {
  display: flex;
  align-items: center;
  gap: 10px;
}

.top-rank {
  font-size: 0.75rem;
  font-weight: 700;
  color: #94a3b8;
  width: 22px;
}

.top-thumb {
  width: 36px;
  height: 36px;
  border-radius: 6px;
  object-fit: cover;
  border: 1px solid var(--border);
}

.top-thumb-placeholder {
  width: 36px;
  height: 36px;
  border-radius: 6px;
  background-color: #f1f5f9;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #94a3b8;
}

.top-item-info {
  display: flex;
  flex-direction: column;
}

.top-item-name {
  font-size: 0.85rem;
  font-weight: 600;
  color: var(--text-main);
  max-width: 180px;
  white-space: nowrap;
  overflow: hidden;
  text-overflow: ellipsis;
}

.top-item-meta {
  font-size: 0.72rem;
  color: var(--text-muted);
}

.top-item-total {
  font-size: 0.9rem;
  color: var(--primary);
}
</style>

