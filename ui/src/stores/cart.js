import { ref, computed } from 'vue'
import { cartAPI } from '@/services/api'

// Global cart state
const cartId = ref(localStorage.getItem('cartId') || null)
const cartItems = ref([])
const loading = ref(false)

export function useCart() {
  // Computed properties
  const itemCount = computed(() => {
    return cartItems.value.reduce((total, item) => total + item.quantity, 0)
  })

  const totalPrice = computed(() => {
    return cartItems.value.reduce((total, item) => total + (item.quantity * item.product.price), 0)
  })

  // Initialize cart
  async function initializeCart() {
    try {
      loading.value = true
      
      if (!cartId.value) {
        // Create a new cart
        const response = await cartAPI.createCart()
        cartId.value = response.data.id
        localStorage.setItem('cartId', cartId.value)
        cartItems.value = []
      } else {
        // Load existing cart
        await loadCart()
      }
    } catch (error) {
      console.error('Error initializing cart:', error)
      // If cart doesn't exist, create a new one
      if (error.response?.status === 404) {
        const response = await cartAPI.createCart()
        cartId.value = response.data.id
        localStorage.setItem('cartId', cartId.value)
        cartItems.value = []
      }
    } finally {
      loading.value = false
    }
  }

  // Load cart data
  async function loadCart() {
    if (!cartId.value) return
    
    try {
      loading.value = true
      const response = await cartAPI.getCart(cartId.value)
      cartItems.value = response.data.items
    } catch (error) {
      console.error('Error loading cart:', error)
      if (error.response?.status === 404) {
        // Cart not found, create new one
        await initializeCart()
      }
    } finally {
      loading.value = false
    }
  }

  // Add item to cart
  async function addToCart(productId, quantity = 1) {
    if (!cartId.value) {
      await initializeCart()
    }
    
    try {
      loading.value = true
      const response = await cartAPI.addToCart(cartId.value, productId, quantity)
      // Reload cart to get updated data
      await loadCart()
      return response.data
    } catch (error) {
      console.error('Error adding to cart:', error)
      throw error
    } finally {
      loading.value = false
    }
  }

  // Remove item from cart
  async function removeFromCart(itemId) {
    if (!cartId.value) return
    
    try {
      loading.value = true
      await cartAPI.removeFromCart(cartId.value, itemId)
      // Reload cart to get updated data
      await loadCart()
    } catch (error) {
      console.error('Error removing from cart:', error)
      throw error
    } finally {
      loading.value = false
    }
  }

  // Clear cart (for logout or reset)
  function clearCart() {
    cartId.value = null
    cartItems.value = []
    localStorage.removeItem('cartId')
  }

  return {
    // State
    cartId,
    cartItems,
    loading,
    
    // Computed
    itemCount,
    totalPrice,
    
    // Methods
    initializeCart,
    loadCart,
    addToCart,
    removeFromCart,
    clearCart
  }
}