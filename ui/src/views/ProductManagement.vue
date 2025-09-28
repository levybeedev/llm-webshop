<template>
  <div class="max-w-7xl mx-auto px-4 py-5">
    <!-- Header -->
    <div class="mb-6">
      <h1 class="text-lg font-normal text-foreground">Product Management</h1>
    </div>

    <!-- Search and Add Section -->
    <div class="mb-6 flex gap-4 items-center justify-between">
      <!-- Search Input -->
      <div class="relative flex-1 max-w-md">
        <div class="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none">
          <svg class="h-4 w-4 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="m21 21-5.197-5.197m0 0A7.5 7.5 0 1 0 5.196 5.196a7.5 7.5 0 0 0 10.607 10.607Z" />
          </svg>
        </div>
        <input
          v-model="searchQuery"
          type="text"
          placeholder="Search products..."
          class="block w-full pl-10 pr-3 py-2 border-0 rounded-lg bg-input text-sm text-foreground placeholder-placeholder focus:ring-0 focus:outline-none"
        />
      </div>

      <!-- Add Product Button -->
      <button
        @click="openAddDialog"
        class="inline-flex items-center px-4 py-2 bg-primary border border-transparent rounded-lg text-sm font-medium text-white hover:bg-primary/90 focus:outline-none focus:ring-0"
      >
        <svg class="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4" />
        </svg>
        Add Product
      </button>
    </div>

    <!-- Loading State -->
    <div v-if="loading" class="flex justify-center items-center py-12">
      <div class="animate-spin rounded-full h-8 w-8 border-b-2 border-primary"></div>
    </div>

    <!-- Product Grid -->
    <div v-else class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 xl:grid-cols-4 gap-6">
      <div
        v-for="product in filteredProducts"
        :key="product.id"
        class="bg-card border border-border rounded-xl p-6 shadow-sm hover:shadow-md transition-shadow"
      >
        <!-- Product Title -->
        <h4 class="text-sm font-normal text-foreground leading-none mb-4">
          {{ product.name }}
        </h4>

        <!-- Product Description -->
        <div class="mb-4">
          <p class="text-xs text-muted leading-relaxed">
            {{ product.description || 'No description available' }}
          </p>
        </div>

        <!-- Price and Stock -->
        <div class="flex justify-between items-center mb-4">
          <span class="text-xs text-muted">Stock: {{ product.stock }}</span>
          <span class="text-sm font-medium text-primary">${{ product.price.toFixed(2) }}</span>
        </div>

        <!-- Action Buttons -->
        <div class="flex gap-2">
          <!-- Add to Cart Button -->
          <button
            @click="addToCart(product)"
            :disabled="product.stock === 0 || addingToCart"
            class="inline-flex items-center px-3 py-2 bg-primary border border-transparent rounded-lg text-xs font-medium text-white hover:bg-primary/90 focus:outline-none focus:ring-0 disabled:opacity-50 disabled:cursor-not-allowed"
            :title="product.stock === 0 ? 'Out of stock' : 'Add to cart'"
          >
            <svg class="w-3 h-3" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4" />
            </svg>
            <span v-if="product.stock === 0" class="ml-1">Out of Stock</span>
          </button>

          <button
            @click="viewProduct(product)"
            class="inline-flex items-center px-3 py-2 border border-border rounded-lg text-xs font-medium text-foreground bg-white hover:bg-gray-50 focus:outline-none focus:ring-0"
          >
            <svg class="w-3 h-3 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M15 12a3 3 0 11-6 0 3 3 0 016 0z" />
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M2.458 12C3.732 7.943 7.523 5 12 5c4.478 0 8.268 2.943 9.542 7-1.274 4.057-5.064 7-9.542 7-4.477 0-8.268-2.943-9.542-7z" />
            </svg>
            View
          </button>

          <button
            @click="editProduct(product)"
            class="inline-flex items-center px-3 py-2 border border-border rounded-lg text-xs font-medium text-foreground bg-white hover:bg-gray-50 focus:outline-none focus:ring-0"
          >
            <svg class="w-3 h-3 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M11 5H6a2 2 0 00-2 2v11a2 2 0 002 2h11a2 2 0 002-2v-5m-1.414-9.414a2 2 0 112.828 2.828L11.828 15H9v-2.828l8.586-8.586z" />
            </svg>
            Edit
          </button>

          <button
            @click="deleteProduct(product)"
            class="inline-flex items-center px-3 py-2 bg-danger border border-transparent rounded-lg text-xs font-medium text-white hover:bg-danger/90 focus:outline-none focus:ring-0"
          >
            <svg class="w-3 h-3" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M19 7l-.867 12.142A2 2 0 0116.138 21H7.862a2 2 0 01-1.995-1.858L5 7m5 4v6m4-6v6m1-10V4a1 1 0 00-1-1h-4a1 1 0 00-1 1v3M4 7h16" />
            </svg>
          </button>
        </div>
      </div>
    </div>

    <!-- Empty State -->
    <div v-if="!loading && filteredProducts.length === 0" class="text-center py-12">
      <svg class="mx-auto h-12 w-12 text-gray-400" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M20 13V6a2 2 0 00-2-2H6a2 2 0 00-2 2v7m16 0v5a2 2 0 01-2 2H6a2 2 0 01-2-2v-5m16 0h-2M4 13h2m8-8v2m0 0V4.5m0 3.5h.01" />
      </svg>
      <h3 class="mt-2 text-sm font-medium text-gray-900">No products</h3>
      <p class="mt-1 text-sm text-gray-500">Get started by creating a new product.</p>
      <div class="mt-6">
        <button
          @click="openAddDialog"
          class="inline-flex items-center px-4 py-2 bg-primary border border-transparent rounded-lg text-sm font-medium text-white hover:bg-primary/90 focus:outline-none focus:ring-0"
        >
          <svg class="w-4 h-4 mr-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
            <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M12 4v16m8-8H4" />
          </svg>
          Add Product
        </button>
      </div>
    </div>

    <!-- Add Product Dialog -->
    <ProductDialog
      v-if="showAddDialog"
      :is-open="showAddDialog"
      mode="add"
      @close="closeAddDialog"
      @save="handleAddProduct"
    />

    <!-- Edit Product Dialog -->
    <ProductDialog
      v-if="showEditDialog"
      :is-open="showEditDialog"
      mode="edit"
      :product="selectedProduct"
      @close="closeEditDialog"
      @save="handleEditProduct"
    />

    <!-- View Product Dialog -->
    <ViewProductDialog
      v-if="showViewDialog"
      :is-open="showViewDialog"
      :product="selectedProduct"
      @close="closeViewDialog"
    />

    <!-- Delete Confirmation Dialog -->
    <DeleteConfirmDialog
      v-if="showDeleteDialog"
      :is-open="showDeleteDialog"
      :product="selectedProduct"
      @close="closeDeleteDialog"
      @confirm="handleDeleteProduct"
    />

    <!-- Cart Component -->
    <Cart />
  </div>
</template>

<script>
import { ref, computed, onMounted } from 'vue'
import { productAPI } from '../services/api'
import ProductDialog from '../components/ProductDialog.vue'
import ViewProductDialog from '../components/ViewProductDialog.vue'
import DeleteConfirmDialog from '../components/DeleteConfirmDialog.vue'
import Cart from '../components/Cart.vue'
import { useCart } from '../stores/cart'

export default {
  name: 'ProductManagement',
  components: {
    ProductDialog,
    ViewProductDialog,
    DeleteConfirmDialog,
    Cart
  },
  setup() {
    const products = ref([])
    const loading = ref(false)
    const searchQuery = ref('')
    const showAddDialog = ref(false)
    const showEditDialog = ref(false)
    const showViewDialog = ref(false)
    const showDeleteDialog = ref(false)
    const selectedProduct = ref(null)
    const addingToCart = ref(false)

    // Cart functionality
    const { addToCart: addItemToCart } = useCart()

    const filteredProducts = computed(() => {
      if (!searchQuery.value) return products.value
      return products.value.filter(product =>
        product.name.toLowerCase().includes(searchQuery.value.toLowerCase()) ||
        (product.description && product.description.toLowerCase().includes(searchQuery.value.toLowerCase()))
      )
    })

    const fetchProducts = async () => {
      loading.value = true
      try {
        const response = await productAPI.getProducts()
        products.value = response.data
      } catch (error) {
        console.error('Error fetching products:', error)
      } finally {
        loading.value = false
      }
    }

    const openAddDialog = () => {
      showAddDialog.value = true
    }

    const closeAddDialog = () => {
      showAddDialog.value = false
    }

    const openEditDialog = () => {
      showEditDialog.value = true
    }

    const closeEditDialog = () => {
      showEditDialog.value = false
      selectedProduct.value = null
    }

    const openViewDialog = () => {
      showViewDialog.value = true
    }

    const closeViewDialog = () => {
      showViewDialog.value = false
      selectedProduct.value = null
    }

    const openDeleteDialog = () => {
      showDeleteDialog.value = true
    }

    const closeDeleteDialog = () => {
      showDeleteDialog.value = false
      selectedProduct.value = null
    }

    const viewProduct = (product) => {
      selectedProduct.value = product
      openViewDialog()
    }

    const editProduct = (product) => {
      selectedProduct.value = { ...product }
      openEditDialog()
    }

    const deleteProduct = (product) => {
      selectedProduct.value = product
      openDeleteDialog()
    }

    const handleDeleteProduct = async (product) => {
      try {
        await productAPI.deleteProduct(product.id)
        products.value = products.value.filter(p => p.id !== product.id)
        closeDeleteDialog()
      } catch (error) {
        console.error('Error deleting product:', error)
        let errorMessage = 'Error deleting product'
        if (error.response) {
          errorMessage = error.response.data.detail || error.response.data.message || errorMessage
        } else if (error.message) {
          errorMessage = error.message
        }
        alert(errorMessage)
        closeDeleteDialog()
      }
    }

    const handleAddProduct = async (productData) => {
      try {
        console.log('Creating product with data:', productData)
        const response = await productAPI.createProduct(productData)
        console.log('Product created successfully:', response.data)
        products.value.push(response.data)
        closeAddDialog()
      } catch (error) {
        console.error('Error creating product:', error)
        let errorMessage = 'Error creating product'
        if (error.response) {
          errorMessage = error.response.data.detail || error.response.data.message || errorMessage
        } else if (error.message) {
          errorMessage = error.message
        }
        alert(errorMessage)
        throw error
      }
    }

    const handleEditProduct = async (productData) => {
      try {
        const response = await productAPI.updateProduct(selectedProduct.value.id, productData)
        const index = products.value.findIndex(p => p.id === selectedProduct.value.id)
        if (index !== -1) {
          products.value[index] = response.data
        }
        closeEditDialog()
      } catch (error) {
        console.error('Error updating product:', error)
        throw error
      }
    }

    const addToCart = async (product) => {
      if (product.stock === 0) return
      
      addingToCart.value = true
      try {
        await addItemToCart(product.id, 1)
        // Update the product stock in local state
        const productIndex = products.value.findIndex(p => p.id === product.id)
        if (productIndex !== -1) {
          products.value[productIndex].stock -= 1
        }
      } catch (error) {
        console.error('Error adding to cart:', error)
        let errorMessage = 'Failed to add product to cart'
        if (error.response?.data?.detail) {
          errorMessage = error.response.data.detail
        }
        alert(errorMessage)
      } finally {
        addingToCart.value = false
      }
    }

    onMounted(() => {
      fetchProducts()
    })

    return {
      products,
      loading,
      searchQuery,
      filteredProducts,
      showAddDialog,
      showEditDialog,
      showViewDialog,
      showDeleteDialog,
      selectedProduct,
      addingToCart,
      openAddDialog,
      closeAddDialog,
      viewProduct,
      editProduct,
      deleteProduct,
      handleAddProduct,
      handleEditProduct,
      handleDeleteProduct,
      closeEditDialog,
      closeViewDialog,
      closeDeleteDialog,
      addToCart
    }
  }
}
</script>
