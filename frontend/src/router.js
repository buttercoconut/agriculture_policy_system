import { createRouter, createWebHistory } from 'vue-router'
import PolicyDashboard from './views/PolicyDashboard.vue'
import FarmAnalysis from './views/FarmAnalysis.vue'

const routes = [
  { path: '/', redirect: '/policies' },
  { path: '/policies', component: PolicyDashboard },
  { path: '/analysis', component: FarmAnalysis },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

export default router
