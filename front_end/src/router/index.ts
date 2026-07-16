// src/router/index.ts
import { createRouter, createWebHistory } from 'vue-router'
import { useUserStore } from '@/stores'
import DefaultLayout from '@/layouts/DefaultLayout.vue'
import AdminLayout from '@/layouts/AdminLayout.vue'
import UserLayout from '@/layouts/UserLayout.vue'
import publicRoutes from './modules/public'
import adminRoutes from './modules/admin'
import userRoutes from './modules/user'

const router = createRouter({
  history: createWebHistory(),
  routes: [
    {
      path: '/',
      redirect: '/index'
    },
    {
      path: '/login',
      children: publicRoutes.filter(r => r.path === '/login')
    },
    {
      path: '/',
      component: DefaultLayout,
      children: publicRoutes.filter(r => r.path !== '/login')
    },
    {
      path: '/admin',
      component: AdminLayout,
      children: adminRoutes
    },
    {
      path: '/user',
      component: UserLayout,
      children: userRoutes
    }
  ]
})

// 路由白名单（无需登录）
const whiteList = ['/login']

// 路由守卫
router.beforeEach((to, from, next) => {
  const userStore = useUserStore()

  // 恢复登录状态
  if (!userStore.isLogin && localStorage.getItem('isLogin') === 'true') {
    userStore.restoreLogin()
  }

  if (whiteList.includes(to.path)) {
    // 白名单路由
    if (userStore.isLogin && to.path === '/login') {
      // 已登录访问登录页，重定向到首页
      if (userStore.isAdmin()) {
        next('/admin/dashboard')
      } else {
        next('/user/book/query')
      }
    } else {
      next()
    }
  } else {
    // 需要登录的路由
    if (!userStore.isLogin) {
      // 未登录，重定向到登录页
      next('/login')
    } else {
      // 检查角色权限
      if (to.meta.roles) {
        const roles = to.meta.roles as string[]
        console.log('roles:', roles)
        const hasPermission = userStore.userInfo?.role?.role_name
        if (!hasPermission) {
          // 无权限，重定向到首页
          if (userStore.isAdmin()) {
            // next('/admin/dashboard')
            next()
          } else {
            // next('/user/book/query')
            next()
          }
        } else {
          next()
        }
      } else {
        next()
      }
    }
  }
})

export default router
