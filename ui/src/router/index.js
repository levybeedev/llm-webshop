import { createRouter, createWebHistory } from 'vue-router'
import ProductManagement from '../views/ProductManagement.vue'

const routes = [
  {
    path: '/',
    name: 'ProductManagement',
    component: ProductManagement
  }
]

const router = createRouter({
  history: createWebHistory(),
  routes
})

export default router
