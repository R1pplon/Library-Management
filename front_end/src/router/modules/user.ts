export default [
  {
    path: '/user',
    name: 'user_index',
    component: () => import('@/views/public/Index.vue'),
  },
  {
    path: '/user/book/query',
    name: 'BookQuery',
    component: () => import('@/views/user/BookQuery.vue'),
    meta: { title: '图书查询', requiresAuth: true, roles: ['USER'] }
  },
  {
    path: '/user/book/borrow',
    name: 'BookBorrow',
    component: () => import('@/views/user/BookBorrow.vue'),
    meta: { title: '借阅管理', requiresAuth: true, roles: ['USER'] }
  },
  {
    path: '/user/book/collect',
    name: 'BookCollect',
    component: () => import('@/views/user/BookCollect.vue'),
    meta: { title: '我的收藏', requiresAuth: true, roles: ['USER'] }
  }
]
