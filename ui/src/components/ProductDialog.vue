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
        <div class="mb-6">
          <h3 class="text-lg font-medium leading-6 text-foreground">
            {{ mode === 'add' ? 'Add New Product' : 'Edit Product' }}
          </h3>
        </div>

        <!-- Form -->
        <form @submit.prevent="handleSubmit" class="space-y-6">
          <!-- Product Name -->
          <div>
            <label for="name" class="block text-sm font-medium text-foreground mb-2">
              Product Name
            </label>
            <input
              id="name"
              v-model="form.name"
              type="text"
              required
              class="block w-full rounded-lg border border-border bg-input px-3 py-2 text-sm text-foreground placeholder-placeholder focus:border-primary focus:outline-none focus:ring-0"
              placeholder="Enter product name"
            />
            <p v-if="errors.name" class="mt-1 text-sm text-danger">{{ errors.name }}</p>
          </div>

          <!-- Description -->
          <div>
            <label for="description" class="block text-sm font-medium text-foreground mb-2">
              Description
            </label>
            <textarea
              id="description"
              v-model="form.description"
              rows="3"
              class="block w-full rounded-lg border border-border bg-input px-3 py-2 text-sm text-foreground placeholder-placeholder focus:border-primary focus:outline-none focus:ring-0 resize-none"
              placeholder="Enter product description"
            ></textarea>
            <p v-if="errors.description" class="mt-1 text-sm text-danger">{{ errors.description }}</p>
          </div>

          <!-- Price and Stock Row -->
          <div class="grid grid-cols-2 gap-4">
            <!-- Price -->
            <div>
              <label for="price" class="block text-sm font-medium text-foreground mb-2">
                Price ($)
              </label>
              <input
                id="price"
                v-model.number="form.price"
                type="number"
                step="0.01"
                min="0"
                required
                class="block w-full rounded-lg border border-border bg-input px-3 py-2 text-sm text-foreground placeholder-placeholder focus:border-primary focus:outline-none focus:ring-0"
                placeholder="0.00"
              />
              <p v-if="errors.price" class="mt-1 text-sm text-danger">{{ errors.price }}</p>
            </div>

            <!-- Stock -->
            <div>
              <label for="stock" class="block text-sm font-medium text-foreground mb-2">
                Stock Quantity
              </label>
              <input
                id="stock"
                v-model.number="form.stock"
                type="number"
                min="0"
                required
                class="block w-full rounded-lg border border-border bg-input px-3 py-2 text-sm text-foreground placeholder-placeholder focus:border-primary focus:outline-none focus:ring-0"
                placeholder="0"
              />
              <p v-if="errors.stock" class="mt-1 text-sm text-danger">{{ errors.stock }}</p>
            </div>
          </div>

          <!-- Action buttons -->
          <div class="mt-8 flex justify-end space-x-3">
            <button
              type="button"
              @click="closeDialog"
              class="inline-flex justify-center rounded-lg border border-border bg-white px-4 py-2 text-sm font-medium text-foreground hover:bg-gray-50 focus:outline-none focus:ring-0"
            >
              Cancel
            </button>
            <button
              type="submit"
              :disabled="submitting"
              class="inline-flex justify-center rounded-lg border border-transparent bg-primary px-4 py-2 text-sm font-medium text-white hover:bg-primary/90 focus:outline-none focus:ring-0 disabled:opacity-50 disabled:cursor-not-allowed"
            >
              <svg v-if="submitting" class="animate-spin -ml-1 mr-2 h-4 w-4 text-white" fill="none" viewBox="0 0 24 24">
                <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
                <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
              </svg>
              {{ submitting ? 'Saving...' : (mode === 'add' ? 'Add New Product' : 'Save Changes') }}
            </button>
          </div>
        </form>
      </div>
    </div>
  </div>
</template>

<script>
import { ref, reactive, watch } from 'vue'

export default {
  name: 'ProductDialog',
  props: {
    isOpen: {
      type: Boolean,
      default: false
    },
    mode: {
      type: String,
      default: 'add',
      validator: (value) => ['add', 'edit'].includes(value)
    },
    product: {
      type: Object,
      default: null
    }
  },
  emits: ['close', 'save'],
  setup(props, { emit }) {
    const form = reactive({
      name: '',
      description: '',
      price: 0,
      stock: 0
    })
    
    const errors = ref({})
    const submitting = ref(false)

    // Watch for product changes when in edit mode
    watch(() => props.product, (newProduct) => {
      if (newProduct && props.mode === 'edit') {
        form.name = newProduct.name || ''
        form.description = newProduct.description || ''
        form.price = newProduct.price || 0
        form.stock = newProduct.stock || 0
      }
    }, { immediate: true })

    // Reset form when dialog opens in add mode
    watch(() => props.isOpen, (isOpen) => {
      if (isOpen && props.mode === 'add') {
        resetForm()
      }
      if (isOpen) {
        errors.value = {}
      }
    })

    const resetForm = () => {
      form.name = ''
      form.description = ''
      form.price = 0
      form.stock = 0
    }

    const validateForm = () => {
      const newErrors = {}

      if (!form.name.trim()) {
        newErrors.name = 'Product name is required'
      } else if (form.name.length < 2) {
        newErrors.name = 'Product name must be at least 2 characters'
      }

      if (form.price < 0) {
        newErrors.price = 'Price cannot be negative'
      } else if (isNaN(form.price) || form.price === '') {
        newErrors.price = 'Price must be a valid number'
      }

      if (form.stock < 0) {
        newErrors.stock = 'Stock cannot be negative'
      } else if (isNaN(form.stock) || form.stock === '') {
        newErrors.stock = 'Stock must be a valid number'
      }

      errors.value = newErrors
      return Object.keys(newErrors).length === 0
    }

    const closeDialog = () => {
      emit('close')
    }

    const handleSubmit = async () => {
      if (!validateForm()) {
        return
      }

      submitting.value = true
      
      try {
        const productData = {
          name: form.name.trim(),
          description: form.description.trim(),
          price: parseFloat(form.price),
          stock: parseInt(form.stock)
        }

        console.log('Submitting product data:', productData)
        emit('save', productData)
      } catch (error) {
        console.error('Error saving product:', error)
        // Handle error - could show a toast or set an error message
        alert('Error saving product: ' + error.message)
      } finally {
        submitting.value = false
      }
    }

    return {
      form,
      errors,
      submitting,
      closeDialog,
      handleSubmit
    }
  }
}
</script>
