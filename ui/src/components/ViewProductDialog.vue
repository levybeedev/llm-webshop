<template>
  <!-- Dialog Overlay -->
  <div v-if="isOpen" class="fixed inset-0 z-50 overflow-y-auto">
    <div class="flex min-h-full items-end justify-center p-4 text-center sm:items-center sm:p-0">
      <!-- Background overlay -->
      <div
        class="fixed inset-0 bg-gray-500 bg-opacity-75 transition-opacity"
        @click="closeDialog"
      ></div>

      <!-- Dialog panel -->
      <div class="relative transform overflow-hidden rounded-lg bg-white px-6 py-6 text-left shadow-xl transition-all sm:my-8 sm:w-full sm:max-w-lg">
        <!-- Dialog header -->
        <div class="flex items-center justify-between mb-6">
          <h3 class="text-lg font-medium leading-6 text-foreground">
            Product Details
          </h3>
          <button
            @click="closeDialog"
            class="text-gray-400 hover:text-gray-600 focus:outline-none"
          >
            <svg class="h-5 w-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
            </svg>
          </button>
        </div>

        <!-- Product Information -->
        <div v-if="product" class="space-y-6">
          <!-- Product Name -->
          <div>
            <div class="text-lg font-medium text-foreground">
              {{ product.name }}
            </div>
          </div>

          <!-- Description -->
          <div>
            <div class="text-sm text-foreground">
              {{ product.description || 'No description provided' }}
            </div>
          </div>

          <!-- Delimiter -->
          <div class="border-t border-border"></div>

          <!-- Price and Stock Row -->
          <div class="grid grid-cols-2 gap-4">
            <!-- Price -->
            <div>
              <label class="block text-sm text-foreground mb-2">
                Price
              </label>
              <div class="text-sm font-medium text-foreground">
                ${{ product.price.toFixed(2) }}
              </div>
            </div>

            <!-- Stock -->
            <div>
              <label class="block text-sm text-foreground mb-2">
                Stock Quantity
              </label>
              <div class="text-sm font-medium text-foreground">
                {{ product.stock }}
              </div>
            </div>
          </div>

          <!-- Additional Info -->
          <div v-if="product.id" class="pt-4">
            <div class="grid grid-cols-2 gap-4 text-xs text-muted">
              <div>
                <span class="font-medium">Product ID:</span> {{ product.id }}
              </div>
              <div v-if="product.created_at">
                <span class="font-medium">Created:</span> {{ formatDate(product.created_at) }}
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  name: 'ViewProductDialog',
  props: {
    isOpen: {
      type: Boolean,
      default: false
    },
    product: {
      type: Object,
      default: null
    }
  },
  emits: ['close'],
  setup(props, { emit }) {
    const closeDialog = () => {
      emit('close')
    }

    const formatDate = (dateString) => {
      if (!dateString) return 'N/A'
      try {
        return new Date(dateString).toLocaleDateString()
      } catch {
        return 'N/A'
      }
    }

    return {
      closeDialog,
      formatDate
    }
  }
}
</script>
