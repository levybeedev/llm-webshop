import axios from 'axios'

const API_BASE_URL = 'http://localhost:8000'

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  }
})

export const productAPI = {
  // Get all products
  getProducts() {
    return api.get('/products/')
  },

  // Get product by ID
  getProduct(id) {
    return api.get(`/products/${id}`)
  },

  // Create new product
  createProduct(product) {
    return api.post('/products/', product)
  },

  // Update product
  updateProduct(id, product) {
    return api.put(`/products/${id}`, product)
  },

  // Delete product
  deleteProduct(id) {
    return api.delete(`/products/${id}`)
  }
}

export default api
