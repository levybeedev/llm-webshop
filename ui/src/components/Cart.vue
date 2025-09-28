<template>
  <div class="fixed bottom-4 left-4 z-50">
    <!-- Cart Icon Button -->
    <button
      @click="toggleCart"
      class="relative bg-primary hover:bg-primary/90 text-white rounded-full p-3 shadow-lg transition-all duration-200"
    >
      <!-- Cart Icon -->
      <svg class="w-6 h-6" fill="none" stroke="currentColor" viewBox="0 0 24 24">
        <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" 
              d="M3 3h2l.4 2M7 13h10l4-8H5.4m0 0L7 13m0 0l-1.5 6M7 13l-1.5-6M17 13v6a2 2 0 01-2 2H9a2 2 0 01-2 2v-6m8 0V9a2 2 0 00-2-2H9a2 2 0 00-2 2v4.01" />
      </svg>
      
      <!-- Item Count Badge -->
      <span 
        v-if="itemCount > 0" 
        class="absolute -top-2 -right-2 bg-danger text-white text-xs font-bold rounded-full h-5 w-5 flex items-center justify-center"
      >
        {{ itemCount }}
      </span>
    </button>

    <!-- Cart Dropdown -->
    <div
      v-if="isOpen"
      class="absolute bottom-16 left-0 bg-white border border-border rounded-lg shadow-xl w-80 max-h-96 overflow-hidden"
    >
      <!-- Header -->
      <div class="p-4 border-b border-border">
        <div class="flex items-center justify-between">
          <h3 class="font-medium text-foreground">Shopping Cart</h3>
          <button
            @click="toggleCart"
            class="text-muted hover:text-foreground"
          >
            <svg class="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
              <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
            </svg>
          </button>
        </div>
      </div>

      <!-- Loading State -->
      <div v-if="loading" class="p-4 text-center">
        <div class="animate-spin rounded-full h-8 w-8 border-b-2 border-primary mx-auto"></div>
        <p class="text-muted text-sm mt-2">Loading cart...</p>
      </div>

      <!-- Empty Cart -->
      <div v-else-if="cartItems.length === 0" class="p-6 text-center">
        <svg class="w-12 h-12 text-muted mx-auto mb-2" fill="none" stroke="currentColor" viewBox="0 0 24 24">
          <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" 
                d="M3 3h2l.4 2M7 13h10l4-8H5.4m0 0L7 13m0 0l-1.5 6M7 13l-1.5-6M17 13v6a2 2 0 01-2 2H9a2 2 0 01-2 2v-6m8 0V9a2 2 0 00-2-2H9a2 2 0 00-2 2v4.01" />
        </svg>
        <p class="text-muted text-sm">Your cart is empty</p>
      </div>

      <!-- Cart Items -->
      <div v-else class="max-h-60 overflow-y-auto">
        <div
          v-for="item in cartItems"
          :key="item.id"
          class="p-4 border-b border-border last:border-b-0"
        >
          <div class="flex items-start gap-3">
            <div class="flex-1">
              <h4 class="text-sm font-medium text-foreground">
                {{ item.product.name }}
              </h4>
              <p class="text-xs text-muted mt-1">
                ${{ item.product.price.toFixed(2) }} × {{ item.quantity }}
              </p>
            </div>
            <div class="flex items-center gap-2">
              <span class="text-sm font-medium text-primary">
                ${{ (item.product.price * item.quantity).toFixed(2) }}
              </span>
              <button
                @click="removeFromCart(item.id)"
                class="text-danger hover:text-danger/80 p-1"
                title="Remove item"
              >
                <svg class="w-4 h-4" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                  <path stroke-linecap="round" stroke-linejoin="round" stroke-width="2" d="M6 18L18 6M6 6l12 12" />
                </svg>
              </button>
            </div>
          </div>
        </div>
      </div>

      <!-- Footer with Total -->
      <div v-if="cartItems.length > 0" class="p-4 border-t border-border bg-gray-50">
        <div class="flex items-center justify-between mb-3">
          <span class="font-medium text-foreground">Total:</span>
          <span class="text-lg font-bold text-primary">
            ${{ totalPrice.toFixed(2) }}
          </span>
        </div>
        <button
          class="w-full bg-primary hover:bg-primary/90 text-white py-2 px-4 rounded-lg text-sm font-medium transition-colors"
          @click="checkout"
        >
          Proceed to Checkout
        </button>
      </div>
    </div>

    <!-- Backdrop -->
    <div
      v-if="isOpen"
      @click="toggleCart"
      class="fixed inset-0 -z-10"
    ></div>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import { useCart } from '@/stores/cart'

export default {
  name: 'Cart',
  setup() {
    const isOpen = ref(false)
    const { 
      cartItems, 
      loading, 
      itemCount, 
      totalPrice, 
      initializeCart, 
      removeFromCart: removeItem 
    } = useCart()

    const toggleCart = () => {
      isOpen.value = !isOpen.value
    }

    const removeFromCart = async (itemId) => {
      try {
        await removeItem(itemId)
      } catch (error) {
        console.error('Failed to remove item:', error)
        // You could add a toast notification here
      }
    }

    const checkout = () => {
      // TODO: Implement checkout functionality
      alert('Checkout functionality not implemented yet!')
    }

    onMounted(() => {
      initializeCart()
    })

    return {
      isOpen,
      cartItems,
      loading,
      itemCount,
      totalPrice,
      toggleCart,
      removeFromCart,
      checkout
    }
  }
}
</script>