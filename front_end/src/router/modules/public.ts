export default [
  {
    path: '/login',
    name: 'Login',
    component: () => import('@/views/public/Login.vue'),
    meta: { title: '登录', noAuth: true }
  },
  {
    path: '/index',
    name: 'Index',
    component: () => import('@/views/public/Index.vue'),
    meta: { title: '用户首页', requiresAuth: true }
  },
  {
    path: '/profile',
    name: 'Profile',
    component: () => import('@/views/public/Profile.vue'),
    meta: { title: '个人中心', requiresAuth: true }
  }
]
