import component from 'element-plus/es/components/tree-select/src/tree-select-option.mjs';

export default [
  {
    path: '/admin',
    name: 'admin_index',
    component: () => import('@/views/public/Index.vue'),
  },
  {
    path: '/admin/dashboard',
    name: 'Dashboard',
    component: () => import('@/views/admin/Dashboard.vue'),
    meta: { title: '数据大屏', requiresAuth: true, roles: ['ADMIN'] }
  },
  {
    path: '/admin/publisher',
    name: 'Publisher',
    component: () => import('@/views/admin/Publisher.vue'),
    meta: { title: '出版社管理', requiresAuth: true, roles: ['ADMIN'] }
  },
  {
    path: '/admin/author',
    name: 'Author',
    component: () => import('@/views/admin/Author.vue'),
    meta: { title: '作者管理', requiresAuth: true, roles: ['ADMIN'] }
  },
  {
    path: '/admin/category',
    name: 'Category',
    component: () => import('@/views/admin/Category.vue'),
    meta: { title: '分类管理', requiresAuth: true, roles: ['ADMIN'] }
  },
  {
    path: '/admin/book',
    name: 'Book',
    component: () => import('@/views/admin/Book.vue'),
    meta: { title: '图书管理', requiresAuth: true, roles: ['ADMIN'] }
  },
  {
    path: '/admin/borrow',
    name: 'AdminBorrow',
    component: () => import('@/views/admin/Borrow.vue'),
    meta: { title: '借阅管理', requiresAuth: true, roles: ['ADMIN'] }
  },
  {
    path: '/admin/user',
    name: 'AdminUser',
    component: () => import('@/views/admin/User.vue'),
    meta: { title: '用户管理', requiresAuth: true, roles: ['ADMIN'] }
  },
  {
    path: '/admin/audit',
    name: 'Audit',
    component: () => import('@/views/admin/Audit.vue'),
    meta: { title: '审计管理', requiresAuth: true, roles: ['ADMIN'] }
  },
  {
    path: '/admin/notice',
    name: 'AdminNotice',
    component: () => import('@/views/admin/Notice.vue'),
    meta: { title: '公告管理', requiresAuth: true, roles: ['ADMIN'] }
  },
  {
    path: '/admin/monitor',
    name: 'Monitor',
    component: () => import('@/views/admin/Monitor.vue'),
    meta: { title: '系统监控', requiresAuth: true, roles: ['ADMIN'] }
  }
]
