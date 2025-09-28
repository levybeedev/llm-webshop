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
      <div class="relative transform overflow-hidden rounded-lg bg-white px-6 py-6 text-left shadow-xl transition-all sm:my-8 sm:w-full sm:max-w-md">
        <!-- Dialog content -->
        <div class="text-left">
          <h3 class="text-lg font-medium leading-6 text-gray-900 mb-3">
            Delete Product
          </h3>
          <p class="text-sm text-gray-600 mb-6">
            Are you sure you want to delete "<span class="text-gray-900">{{ product?.name }}</span>"? This action cannot be undone.
          </p>
        </div>

        <!-- Action buttons -->
        <div class="flex gap-3 justify-end">
          <button
            type="button"
            @click="closeDialog"
            class="inline-flex justify-center rounded-lg border border-gray-300 bg-white px-4 py-2 text-sm font-medium text-gray-700 shadow-sm hover:bg-gray-50 focus:outline-none focus:ring-2 focus:ring-gray-500 focus:ring-offset-2"
          >
            Cancel
          </button>
          <button
            type="button"
            @click="confirmDelete"
            :disabled="deleting"
            class="inline-flex justify-center rounded-lg border border-transparent bg-danger px-4 py-2 text-sm font-medium text-white shadow-sm hover:bg-danger/90 focus:outline-none focus:ring-2 focus:ring-danger focus:ring-offset-2 disabled:opacity-50 disabled:cursor-not-allowed"
          >
            <svg v-if="deleting" class="animate-spin -ml-1 mr-2 h-4 w-4 text-white" fill="none" viewBox="0 0 24 24">
              <circle class="opacity-25" cx="12" cy="12" r="10" stroke="currentColor" stroke-width="4"></circle>
              <path class="opacity-75" fill="currentColor" d="M4 12a8 8 0 018-8V0C5.373 0 0 5.373 0 12h4zm2 5.291A7.962 7.962 0 014 12H0c0 3.042 1.135 5.824 3 7.938l3-2.647z"></path>
            </svg>
            {{ deleting ? 'Deleting...' : 'Delete' }}
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
import { ref } from 'vue'

export default {
  name: 'DeleteConfirmDialog',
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
  emits: ['close', 'confirm'],
  setup(props, { emit }) {
    const deleting = ref(false)

    const closeDialog = () => {
      if (!deleting.value) {
        emit('close')
      }
    }

    const confirmDelete = async () => {
      if (!props.product) return
      
      deleting.value = true
      try {
        emit('confirm', props.product)
      } finally {
        // The parent component should handle closing the dialog
        // after successful or failed deletion
      }
    }

    return {
      deleting,
      closeDialog,
      confirmDelete
    }
  }
}
</script>
