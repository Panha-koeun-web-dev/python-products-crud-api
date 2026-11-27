<template>
  <!-- Full-Screen Auth / Login Page when user is not signed in -->
  <div v-if="!isAuthChecked" class="app-preloader">
    <div class="spinner spinner-primary" style="width: 36px; height: 36px; border-width: 3px;"></div>
    <span>Loading application...</span>
  </div>

  <LoginPage
    v-else-if="!currentUser"
    @auth-success="onAuthSuccess"
    @notify="addToast"
  />

  <!-- Main Authenticated Admin / Dashboard Layout -->
  <div v-else class="admin-dashboard-container">
    <!-- Left Sidebar System -->
    <Sidebar
      :currentTab="currentTab"
      :currentUser="currentUser"
      :productCount="products.length"
      @select-tab="currentTab = $event"
      @logout="handleLogout"
    />

    <!-- Main Content Area -->
    <div class="main-wrapper">
      <!-- Top Header Navigation Bar -->
      <header class="top-header">
        <div class="header-left">
          <div class="breadcrumb">
            <span class="breadcrumb-root">Admin Portal</span>
            <span class="breadcrumb-sep">/</span>
            <span class="breadcrumb-current">{{ currentTabTitle }}</span>
          </div>
        </div>

        <div class="header-right">
          <!-- Quick Action: Add Product -->
          <button class="btn btn-primary btn-sm" @click="handleOpenCreate">
            <Plus :size="16" />
            <span>New Product</span>
          </button>
        </div>
      </header>

      <!-- Dynamic Tab Views -->
      <main class="page-content">
        <!-- 1. PRODUCTS VIEW -->
        <section v-if="currentTab === 'products'" class="tab-pane">
          <!-- Action Toolbar -->
          <div class="toolbar-card">
            <div class="toolbar-left">
              <!-- Search box -->
              <div class="search-input-box">
                <Search :size="16" class="search-icon" />
                <input
                  v-model="searchQuery"
                  type="text"
                  placeholder="Search products by name or description..."
                  class="search-input"
                />
                <button v-if="searchQuery" class="search-clear-btn" @click="searchQuery = ''">
                  <X :size="14" />
                </button>
              </div>

              <!-- Stock filter -->
              <div class="filter-dropdown">
                <select v-model="filterStock" class="select-input">
                  <option value="all">All Inventory</option>
                  <option value="in_stock">In Stock (> 5)</option>
                  <option value="low_stock">Low Stock (1 - 5)</option>
                  <option value="out_of_stock">Out of Stock (0)</option>
                </select>
              </div>

              <!-- Sort dropdown -->
              <div class="sort-dropdown">
                <select v-model="sortBy" class="select-input">
                  <option value="id_desc">Newest First</option>
                  <option value="id_asc">Oldest First</option>
                  <option value="name_asc">Name (A-Z)</option>
                  <option value="price_asc">Price (Low to High)</option>
                  <option value="price_desc">Price (High to Low)</option>
                  <option value="qty_desc">Quantity (High to Low)</option>
                </select>
              </div>
            </div>

            <div class="toolbar-right">
              <!-- View Switcher (Grid vs Table) -->
              <div class="view-switcher">
                <button
                  class="view-btn"
                  :class="{ active: viewMode === 'grid' }"
                  @click="viewMode = 'grid'"
                  title="Gallery Cards"
                >
                  <LayoutGrid :size="16" />
                </button>
                <button
                  class="view-btn"
                  :class="{ active: viewMode === 'table' }"
                  @click="viewMode = 'table'"
                  title="Table View"
                >
                  <List :size="16" />
                </button>
              </div>

              <!-- Refresh button -->
              <button class="btn btn-outline btn-icon" @click="fetchProducts" title="Refresh">
                <RefreshCw :size="16" :class="{ 'spin-icon': loadingProducts }" />
              </button>
            </div>
          </div>

          <!-- Loading State -->
          <div v-if="loadingProducts && !products.length" class="loading-state">
            <div class="spinner spinner-primary" style="width: 32px; height: 32px; border-width: 3px;"></div>
            <p class="loading-text">Loading catalog items from PostgreSQL...</p>
          </div>

          <!-- Empty State -->
          <div v-else-if="!filteredProducts.length" class="empty-state">
            <div class="empty-icon-wrap">
              <PackageOpen :size="48" />
            </div>
            <h3 class="empty-title">No products found</h3>
            <p class="empty-desc">
              {{ searchQuery ? `No products match your search "${searchQuery}".` : "Your inventory is currently empty. Add your first product with an image!" }}
            </p>
            <button class="btn btn-primary" @click="handleOpenCreate">
              <Plus :size="16" />
              <span>Add Your First Product</span>
            </button>
          </div>

          <!-- Products Gallery Grid View -->
          <div v-else-if="viewMode === 'grid'" class="products-grid">
            <div
              v-for="product in filteredProducts"
              :key="product.id"
              class="product-card"
            >
              <!-- Card Image Header -->
              <div class="product-img-wrapper">
                <img
                  v-if="product.image_url"
                  :src="product.image_url"
                  :alt="product.name"
                  class="product-img"
                  loading="lazy"
                />
                <div v-else class="product-img-fallback">
                  <Package :size="36" />
                  <span>No Image</span>
                </div>

                <!-- Floating Badges -->
                <span
                  class="stock-badge floating-stock"
                  :class="getStockBadgeClass(product.quantity)"
                >
                  <span class="stock-dot"></span>
                  {{ getStockBadgeLabel(product.quantity) }}
                </span>

                <span class="floating-price">
                  ${{ formatPrice(product.price) }}
                </span>
              </div>

              <!-- Card Details -->
              <div class="product-card-body">
                <div class="card-title-row">
                  <h4 class="product-title" :title="product.name">{{ product.name }}</h4>
                  <span class="product-id">#{{ product.id }}</span>
                </div>
                <p class="product-desc">{{ product.description || 'No description provided.' }}</p>
              </div>

              <div class="product-meta">
                <div class="meta-item">
                  <span class="meta-label">Units in Stock</span>
                  <span class="meta-quantity" :class="{ 'text-danger': product.quantity === 0 }">
                    {{ product.quantity }} units
                  </span>
                </div>
                <div class="meta-item text-right">
                  <span class="meta-label">Created</span>
                  <span class="product-date">{{ formatDate(product.created_at) }}</span>
                </div>
              </div>

              <div class="product-card-footer">
                <div class="product-actions-full">
                  <button
                    class="btn-action edit"
                    @click="handleOpenEdit(product)"
                    title="Edit Product"
                  >
                    <Edit3 :size="15" />
                    <span>Edit</span>
                  </button>
                  <button
                    class="btn-action delete"
                    @click="handleOpenDelete(product)"
                    :title="currentUser?.role === 'admin' ? 'Delete Product (Admin)' : 'Delete Product'"
                  >
                    <Trash2 :size="15" />
                    <span>Delete</span>
                  </button>
                </div>
              </div>
            </div>
          </div>

          <!-- Products Table View -->
          <div v-else class="table-container">
            <table class="products-table">
              <thead>
                <tr>
                  <th style="width: 70px;">ID</th>
                  <th style="width: 70px;">Image</th>
                  <th>Product Details</th>
                  <th style="width: 120px;">Price</th>
                  <th style="width: 120px;">Quantity</th>
                  <th style="width: 130px;">Stock Status</th>
                  <th style="width: 120px;" class="text-right">Actions</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="product in filteredProducts" :key="product.id">
                  <td class="cell-id">#{{ product.id }}</td>
                  <td>
                    <div class="table-thumb-wrap">
                      <img
                        v-if="product.image_url"
                        :src="product.image_url"
                        :alt="product.name"
                        class="table-thumb"
                      />
                      <div v-else class="table-thumb-placeholder">
                        <Package :size="16" />
                      </div>
                    </div>
                  </td>
                  <td>
                    <div class="product-table-info">
                      <span class="font-medium cell-name">{{ product.name }}</span>
                      <span class="cell-desc">{{ product.description || '—' }}</span>
                    </div>
                  </td>
                  <td class="cell-price font-medium">${{ formatPrice(product.price) }}</td>
                  <td class="cell-qty">{{ product.quantity }} units</td>
                  <td>
                    <span
                      class="stock-badge"
                      :class="getStockBadgeClass(product.quantity)"
                    >
                      <span class="stock-dot"></span>
                      {{ getStockBadgeLabel(product.quantity) }}
                    </span>
                  </td>
                  <td class="text-right">
                    <div class="table-actions">
                      <button
                        class="btn-action-icon edit"
                        @click="handleOpenEdit(product)"
                        title="Edit Product"
                      >
                        <Edit3 :size="15" />
                      </button>
                      <button
                        class="btn-action-icon delete"
                        @click="handleOpenDelete(product)"
                        :title="currentUser?.role === 'admin' ? 'Delete Product (Admin)' : 'Delete Product'"
                      >
                        <Trash2 :size="15" />
                      </button>
                    </div>
                  </td>
                </tr>
              </tbody>
            </table>
          </div>
        </section>

        <!-- 2. ANALYTICS VIEW -->
        <AnalyticsView
          v-else-if="currentTab === 'analytics'"
          :products="products"
        />

        <!-- 3. USERS MANAGEMENT VIEW -->
        <UsersView
          v-else-if="currentTab === 'users'"
          :currentUser="currentUser"
          @notify="addToast"
        />

        <!-- 4. SYSTEM & DATABASE VIEW -->
        <SettingsView
          v-else-if="currentTab === 'settings'"
          @notify="addToast"
        />
      </main>
    </div>

    <!-- Modals -->
    <ProductModal
      :isOpen="isProductModalOpen"
      :product="selectedProduct"
      @close="isProductModalOpen = false"
      @saved="onProductSaved"
      @notify="addToast"
    />

    <DeleteModal
      :isOpen="isDeleteModalOpen"
      :product="productToDelete"
      @close="isDeleteModalOpen = false"
      @deleted="onProductDeleted"
      @notify="addToast"
    />

    <!-- Toast Notifications -->
    <Toast :toasts="toasts" @close="removeToast" />
  </div>
</template>

<script setup>
import { computed, onMounted, ref } from 'vue'
import {
  Search,
  X,
  LayoutGrid,
  List,
  RefreshCw,
  Plus,
  PackageOpen,
  Package,
  Edit3,
  Trash2,
} from 'lucide-vue-next'
import api from './api'
import LoginPage from './components/LoginPage.vue'
import Sidebar from './components/Sidebar.vue'
import AnalyticsView from './components/AnalyticsView.vue'
import UsersView from './components/UsersView.vue'
import SettingsView from './components/SettingsView.vue'
import ProductModal from './components/ProductModal.vue'
import DeleteModal from './components/DeleteModal.vue'
import Toast from './components/Toast.vue'

// --- Navigation State ---
const currentTab = ref('products') // 'products', 'analytics', 'users', 'settings'

const currentTabTitle = computed(() => {
  switch (currentTab.value) {
    case 'products':
      return 'Products & Inventory'
    case 'analytics':
      return 'Analytics & Overview'
    case 'users':
      return 'Users Management'
    case 'settings':
      return 'System & Database'
    default:
      return 'Dashboard'
  }
})

// --- State ---
const currentUser = ref(null)
const isAuthChecked = ref(false)
const products = ref([])
const loadingProducts = ref(false)

const searchQuery = ref('')
const filterStock = ref('all')
const sortBy = ref('id_desc')
const viewMode = ref('grid')

// Modals
const isProductModalOpen = ref(false)
const selectedProduct = ref(null)
const isDeleteModalOpen = ref(false)
const productToDelete = ref(null)

// Toasts
const toasts = ref([])
let toastCounter = 0

const addToast = ({ type = 'info', message }) => {
  const id = ++toastCounter
  toasts.value.push({ id, type, message })
  setTimeout(() => {
    removeToast(id)
  }, 4000)
}

const removeToast = (id) => {
  toasts.value = toasts.value.filter((t) => t.id !== id)
}

// --- Auth Handling ---
const initAuth = async () => {
  const token = localStorage.getItem('auth_token')
  const cachedUser = localStorage.getItem('auth_user')

  if (cachedUser) {
    try {
      currentUser.value = JSON.parse(cachedUser)
    } catch (e) {
      currentUser.value = null
    }
  }

  if (token) {
    try {
      const res = await api.get('/auth/me')
      currentUser.value = res.data
      localStorage.setItem('auth_user', JSON.stringify(res.data))
      fetchProducts()
    } catch (err) {
      localStorage.removeItem('auth_token')
      localStorage.removeItem('auth_user')
      currentUser.value = null
    }
  }
  isAuthChecked.value = true
}

const onAuthSuccess = ({ user }) => {
  currentUser.value = user
  fetchProducts()
}

const handleLogout = () => {
  localStorage.removeItem('auth_token')
  localStorage.removeItem('auth_user')
  currentUser.value = null
  addToast({
    type: 'info',
    message: 'You have been signed out.',
  })
}

// --- Products CRUD ---
const fetchProducts = async () => {
  loadingProducts.value = true
  try {
    const res = await api.get('/products')
    products.value = res.data
  } catch (err) {
    addToast({
      type: 'error',
      message: 'Failed to connect to backend. Please check PostgreSQL & FastAPI status.',
    })
  } finally {
    loadingProducts.value = false
  }
}

const handleOpenCreate = () => {
  selectedProduct.value = null
  isProductModalOpen.value = true
}

const handleOpenEdit = (product) => {
  selectedProduct.value = { ...product }
  isProductModalOpen.value = true
}

const handleOpenDelete = (product) => {
  if (currentUser.value?.role !== 'admin') {
    addToast({
      type: 'error',
      message: 'Permission denied: Only Admin accounts can delete products.',
    })
    return
  }
  productToDelete.value = product
  isDeleteModalOpen.value = true
}

const onProductSaved = (savedProduct) => {
  const index = products.value.findIndex((p) => p.id === savedProduct.id)
  if (index !== -1) {
    products.value[index] = savedProduct
  } else {
    products.value.unshift(savedProduct)
  }
}

const onProductDeleted = (deletedId) => {
  products.value = products.value.filter((p) => p.id !== deletedId)
}

// --- Filter & Sorting ---
const filteredProducts = computed(() => {
  let list = [...products.value]

  // Filter query
  if (searchQuery.value.trim()) {
    const q = searchQuery.value.toLowerCase().trim()
    list = list.filter(
      (p) =>
        p.name.toLowerCase().includes(q) ||
        (p.description && p.description.toLowerCase().includes(q))
    )
  }

  // Filter stock level
  if (filterStock.value === 'in_stock') {
    list = list.filter((p) => p.quantity > 5)
  } else if (filterStock.value === 'low_stock') {
    list = list.filter((p) => p.quantity >= 1 && p.quantity <= 5)
  } else if (filterStock.value === 'out_of_stock') {
    list = list.filter((p) => p.quantity === 0)
  }

  // Sorting
  list.sort((a, b) => {
    switch (sortBy.value) {
      case 'id_desc':
        return b.id - a.id
      case 'id_asc':
        return a.id - b.id
      case 'name_asc':
        return a.name.localeCompare(b.name)
      case 'price_asc':
        return Number(a.price) - Number(b.price)
      case 'price_desc':
        return Number(b.price) - Number(a.price)
      case 'qty_desc':
        return b.quantity - a.quantity
      default:
        return 0
    }
  })

  return list
})

// --- Formatting Helpers ---
const formatPrice = (val) => {
  const num = parseFloat(val)
  return isNaN(num) ? '0.00' : num.toFixed(2)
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

const getStockBadgeClass = (qty) => {
  if (qty === 0) return 'stock-out'
  if (qty <= 5) return 'stock-low'
  return 'stock-ok'
}

const getStockBadgeLabel = (qty) => {
  if (qty === 0) return 'Out of Stock'
  if (qty <= 5) return `Low Stock (${qty})`
  return `${qty} in stock`
}

onMounted(() => {
  initAuth()

  window.addEventListener('auth-expired', () => {
    currentUser.value = null
    addToast({
      type: 'info',
      message: 'Your session has expired. Please sign in again.',
    })
  })
})
</script>

<style scoped>
.app-preloader {
  min-height: 100vh;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 14px;
  background-color: #0f172a;
  color: #94a3b8;
  font-size: 0.9rem;
}

.admin-dashboard-container {
  display: flex;
  min-height: 100vh;
  background-color: #f8fafc;
}

.main-wrapper {
  flex: 1;
  display: flex;
  flex-direction: column;
  min-width: 0;
  overflow-x: hidden;
}

/* Top Header */
.top-header {
  height: 64px;
  background-color: #ffffff;
  border-bottom: 1px solid var(--border);
  padding: 0 28px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  position: sticky;
  top: 0;
  z-index: 40;
}

.breadcrumb {
  display: flex;
  align-items: center;
  gap: 8px;
  font-size: 0.875rem;
}

.breadcrumb-root {
  color: var(--text-muted);
  font-weight: 500;
}

.breadcrumb-sep {
  color: #cbd5e1;
}

.breadcrumb-current {
  color: var(--text-main);
  font-weight: 700;
}

.header-right {
  display: flex;
  align-items: center;
  gap: 14px;
}

/* Page Content */
.page-content {
  flex: 1;
  padding: 28px;
  max-width: 1400px;
  width: 100%;
  margin: 0 auto;
}

.tab-pane {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

/* Toolbar Card */
.toolbar-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border);
  border-radius: var(--radius-lg);
  padding: 16px 20px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 16px;
  flex-wrap: wrap;
  box-shadow: var(--shadow-sm);
}

.toolbar-left {
  display: flex;
  align-items: center;
  gap: 12px;
  flex: 1;
  min-width: 300px;
}

.search-input-box {
  position: relative;
  display: flex;
  align-items: center;
  flex: 1;
  max-width: 360px;
}

.search-icon {
  position: absolute;
  left: 12px;
  color: var(--text-light);
  pointer-events: none;
}

.search-input {
  width: 100%;
  padding: 9px 34px 9px 36px;
  font-size: 0.875rem;
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  background-color: var(--bg-main);
  color: var(--text-main);
  transition: var(--transition);
}

.search-input:focus {
  outline: none;
  border-color: var(--border-focus);
  background-color: #ffffff;
  box-shadow: 0 0 0 3px rgba(99, 102, 241, 0.15);
}

.search-clear-btn {
  position: absolute;
  right: 10px;
  background: none;
  border: none;
  color: var(--text-light);
  cursor: pointer;
  display: flex;
  align-items: center;
}

.select-input {
  padding: 9px 12px;
  font-size: 0.875rem;
  border: 1px solid var(--border);
  border-radius: var(--radius-md);
  background-color: var(--bg-main);
  color: var(--text-main);
  cursor: pointer;
  transition: var(--transition);
}

.select-input:focus {
  outline: none;
  border-color: var(--border-focus);
  background-color: #ffffff;
}

.toolbar-right {
  display: flex;
  align-items: center;
  gap: 10px;
}

.view-switcher {
  display: flex;
  background-color: #f1f5f9;
  padding: 3px;
  border-radius: var(--radius-md);
}

.view-btn {
  background: none;
  border: none;
  padding: 6px 8px;
  color: var(--text-muted);
  cursor: pointer;
  border-radius: var(--radius-sm);
  display: flex;
  align-items: center;
  transition: var(--transition);
}

.view-btn.active {
  background-color: #ffffff;
  color: var(--primary);
  box-shadow: var(--shadow-sm);
}

.btn-icon {
  padding: 9px;
  display: flex;
  align-items: center;
  justify-content: center;
}

.spin-icon {
  animation: spin 0.8s linear infinite;
}

/* Products Gallery Grid */
.products-grid {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  gap: 20px;
}

.product-card {
  background-color: var(--bg-card);
  border: 1px solid var(--border);
  border-radius: var(--radius-lg);
  overflow: hidden;
  display: flex;
  flex-direction: column;
  box-shadow: var(--shadow-sm);
  transition: var(--transition);
}

.product-card:hover {
  transform: translateY(-3px);
  box-shadow: var(--shadow-md);
  border-color: #cbd5e1;
}

.product-img-wrapper {
  position: relative;
  width: 100%;
  height: 180px;
  background: #f1f5f9;
  overflow: hidden;
}

.product-img {
  width: 100%;
  height: 100%;
  object-fit: cover;
  transition: transform 0.3s ease;
}

.product-card:hover .product-img {
  transform: scale(1.04);
}

.product-img-fallback {
  width: 100%;
  height: 100%;
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  gap: 6px;
  background: linear-gradient(135deg, #f1f5f9, #e2e8f0);
  color: #94a3b8;
  font-size: 0.75rem;
  font-weight: 500;
}

.floating-stock {
  position: absolute;
  top: 10px;
  left: 10px;
  box-shadow: 0 2px 6px rgba(0, 0, 0, 0.15);
}

.floating-price {
  position: absolute;
  top: 10px;
  right: 10px;
  background-color: rgba(15, 23, 42, 0.85);
  backdrop-filter: blur(4px);
  color: #ffffff;
  font-weight: 700;
  font-size: 0.85rem;
  padding: 4px 10px;
  border-radius: var(--radius-full);
  box-shadow: 0 2px 6px rgba(0, 0, 0, 0.2);
}

.product-card-body {
  padding: 16px 16px 8px 16px;
  flex: 1;
}

.card-title-row {
  display: flex;
  align-items: flex-start;
  justify-content: space-between;
  gap: 8px;
  margin-bottom: 6px;
}

.product-title {
  font-size: 1rem;
  font-weight: 600;
  color: var(--text-main);
  line-height: 1.35;
}

.product-id {
  font-size: 0.75rem;
  color: var(--text-light);
  font-weight: 600;
}

.product-desc {
  font-size: 0.825rem;
  color: var(--text-muted);
  line-height: 1.45;
  display: -webkit-box;
  -webkit-line-clamp: 2;
  -webkit-box-orient: vertical;
  overflow: hidden;
}

.product-meta {
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 10px 16px;
  border-top: 1px dashed var(--border);
  border-bottom: 1px dashed var(--border);
  margin: 0 16px;
}

.meta-item {
  display: flex;
  flex-direction: column;
}

.meta-label {
  font-size: 0.7rem;
  color: var(--text-muted);
  text-transform: uppercase;
  letter-spacing: 0.04em;
  font-weight: 500;
}

.meta-quantity {
  font-size: 0.9rem;
  font-weight: 600;
  color: var(--text-main);
}

.product-date {
  font-size: 0.78rem;
  color: var(--text-light);
}

.product-card-footer {
  padding: 12px 16px 16px 16px;
}

.product-actions-full {
  display: flex;
  gap: 8px;
}

.btn-action {
  flex: 1;
  display: flex;
  align-items: center;
  justify-content: center;
  gap: 6px;
  padding: 7px 10px;
  border-radius: var(--radius-sm);
  border: 1px solid var(--border);
  background-color: #ffffff;
  font-size: 0.8rem;
  font-weight: 600;
  cursor: pointer;
  transition: all 0.15s;
  color: var(--text-main);
}

.btn-action.edit:hover {
  background-color: var(--primary-light);
  color: var(--primary);
  border-color: #c7d2fe;
}

.btn-action.delete:hover {
  background-color: var(--danger-light);
  color: var(--danger);
  border-color: #fecaca;
}

/* Badges */
.stock-badge {
  display: inline-flex;
  align-items: center;
  gap: 5px;
  padding: 3px 8px;
  border-radius: var(--radius-full);
  font-size: 0.75rem;
  font-weight: 600;
}

.stock-dot {
  width: 6px;
  height: 6px;
  border-radius: 50%;
}

.stock-ok { background-color: #dcfce7; color: #15803d; }
.stock-ok .stock-dot { background-color: #10b981; }

.stock-low { background-color: #fef3c7; color: #b45309; }
.stock-low .stock-dot { background-color: #f59e0b; }

.stock-out { background-color: #fee2e2; color: #b91c1c; }
.stock-out .stock-dot { background-color: #ef4444; }

/* Table View */
.table-container {
  background-color: var(--bg-card);
  border: 1px solid var(--border);
  border-radius: var(--radius-lg);
  overflow-x: auto;
  box-shadow: var(--shadow-sm);
}

.products-table {
  width: 100%;
  border-collapse: collapse;
  text-align: left;
  font-size: 0.875rem;
}

.products-table th {
  background-color: #f8fafc;
  padding: 12px 16px;
  font-weight: 600;
  color: var(--text-muted);
  border-bottom: 1px solid var(--border);
}

.products-table td {
  padding: 12px 16px;
  border-bottom: 1px solid #f1f5f9;
  vertical-align: middle;
}

.table-thumb-wrap {
  width: 44px;
  height: 44px;
  border-radius: 6px;
  overflow: hidden;
  border: 1px solid var(--border);
  background: #f1f5f9;
}

.table-thumb {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.table-thumb-placeholder {
  width: 100%;
  height: 100%;
  display: flex;
  align-items: center;
  justify-content: center;
  color: #94a3b8;
}

.product-table-info {
  display: flex;
  flex-direction: column;
}

.cell-id { color: var(--text-light); font-size: 0.8rem; }
.cell-price { color: var(--primary); }
.cell-desc { color: var(--text-muted); font-size: 0.78rem; max-width: 250px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }

.table-actions {
  display: flex;
  align-items: center;
  justify-content: flex-end;
  gap: 6px;
}

.btn-action-icon {
  width: 32px;
  height: 32px;
  border-radius: 6px;
  border: 1px solid var(--border);
  background: transparent;
  display: flex;
  align-items: center;
  justify-content: center;
  cursor: pointer;
  color: var(--text-muted);
  transition: all 0.15s;
}

.btn-action-icon.edit:hover { background-color: var(--primary-light); color: var(--primary); }
.btn-action-icon.delete:hover { background-color: var(--danger-light); color: var(--danger); }

/* Buttons */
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

.btn-sm { padding: 7px 12px; font-size: 0.8rem; }
.btn-primary { background-color: var(--primary); color: #ffffff; }
.btn-primary:hover { background-color: var(--primary-hover); }
.btn-outline { background-color: transparent; border-color: var(--border); color: var(--text-main); }
.btn-outline:hover { background-color: #f8fafc; border-color: #cbd5e1; }

/* Empty & Loading States */
.loading-state,
.empty-state {
  background-color: var(--bg-card);
  border: 1px dashed #cbd5e1;
  border-radius: var(--radius-lg);
  padding: 60px 24px;
  text-align: center;
  display: flex;
  flex-direction: column;
  align-items: center;
  gap: 12px;
}

.empty-icon-wrap {
  width: 72px;
  height: 72px;
  border-radius: 50%;
  background-color: #f1f5f9;
  color: var(--text-light);
  display: flex;
  align-items: center;
  justify-content: center;
  margin-bottom: 6px;
}

.empty-title { font-size: 1.15rem; font-weight: 700; color: var(--text-main); }
.empty-desc { font-size: 0.875rem; color: var(--text-muted); max-width: 400px; margin-bottom: 8px; }
.loading-text { font-size: 0.875rem; color: var(--text-muted); }

.text-right { text-align: right; }
.text-danger { color: var(--danger) !important; }
.font-medium { font-weight: 600; }
</style>
