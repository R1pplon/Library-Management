<script setup lang="ts">
import { useUserStore } from '@/stores'
import { useRouter } from 'vue-router'

const userStore = useUserStore()
const router = useRouter()

const userMenus = [
  { path: '/user/book/query', icon: 'Search', title: '图书查询' },
  { path: '/user/book/borrow', icon: 'Calendar', title: '借阅管理' },
  { path: '/user/book/collect', icon: 'Star', title: '我的收藏' }
]

const handleLogout = async () => {
  await userStore.logout()
  router.push('/login')
}
</script>

<template>
  <div class="user-layout">
    <aside class="sidebar">
      <div class="logo">
        <el-icon :size="24"><Reading /></el-icon>
        <span>图书管理</span>
      </div>
      <el-menu
        router
        background-color="#304156"
        text-color="#bfcbd9"
        active-text-color="#409eff"
      >
        <el-menu-item
          v-for="menu in userMenus"
          :key="menu.path"
          :index="menu.path"
        >
          <el-icon><component :is="menu.icon" /></el-icon>
          <template #title>{{ menu.title }}</template>
        </el-menu-item>
      </el-menu>
    </aside>

    <div class="main-container">
      <header class="navbar">
        <div class="navbar-left">
          <span class="breadcrumb">用户首页 / {{ $route.meta.title }}</span>
        </div>
        <div class="navbar-right">
          <span class="username">{{ userStore.userInfo?.username }}</span>
          <el-button @click="() => router.push('/profile')" size="small">个人中心</el-button>
          <el-button @click="handleLogout" type="danger" size="small">退出登录</el-button>
        </div>
      </header>
      <main class="app-main">
        <router-view></router-view>
      </main>
    </div>
  </div>
</template>

<style scoped>
.user-layout {
  display: flex;
  height: 100vh;
  overflow: hidden;
}

.sidebar {
  width: 200px;
  background-color: #304156;
  display: flex;
  flex-direction: column;
}

.logo {
  height: 60px;
  display: flex;
  align-items: center;
  justify-content: center;
  color: white;
  font-size: 18px;
  font-weight: bold;
  border-bottom: 1px solid #1f2d3d;
}

.logo .el-icon {
  margin-right: 10px;
}

.el-menu {
  border: none;
  flex: 1;
}

.main-container {
  flex: 1;
  display: flex;
  flex-direction: column;
  overflow: hidden;
}

.navbar {
  height: 60px;
  background: white;
  box-shadow: 0 1px 4px rgba(0, 0, 0, 0.08);
  display: flex;
  align-items: center;
  justify-content: space-between;
  padding: 0 20px;
}

.navbar-left {
  display: flex;
  align-items: center;
  gap: 15px;
}

.breadcrumb {
  font-size: 14px;
  color: #666;
}

.navbar-right {
  display: flex;
  align-items: center;
  gap: 10px;
}

.username {
  color: #333;
  font-size: 14px;
}

.app-main {
  flex: 1;
  padding: 20px;
  overflow-y: auto;
  background: #f5f5f5;
}
</style>
