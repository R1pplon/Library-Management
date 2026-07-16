<script setup lang="ts">
import { useUserStore, useAppStore } from '@/stores'
import { useRouter, useRoute } from 'vue-router'
import { computed } from 'vue'

const userStore = useUserStore()
const appStore = useAppStore()
const router = useRouter()
const route = useRoute()

const adminMenus = [
  { path: '/admin/dashboard', icon: 'DataLine', title: '数据大屏' },
  { path: '/admin/publisher', icon: 'OfficeBuilding', title: '出版社管理' },
  { path: '/admin/author', icon: 'User', title: '作者管理' },
  { path: '/admin/category', icon: 'Folder', title: '分类管理' },
  { path: '/admin/book', icon: 'Reading', title: '图书管理' },
  { path: '/admin/borrow', icon: 'Calendar', title: '借阅管理' },
  { path: '/admin/user', icon: 'Avatar', title: '用户管理' },
  { path: '/admin/audit', icon: 'Document', title: '审计管理' },
  { path: '/admin/notice', icon: 'Bell', title: '公告管理' },
  { path: '/admin/monitor', icon: 'Monitor', title: '系统监控' }
]

const activeMenu = computed(() => route.path)

const handleLogout = async () => {
  await userStore.logout()
  router.push('/login')
}
</script>

<template>
  <div class="admin-layout">
    <aside class="sidebar" :class="{ collapsed: appStore.sidebarCollapsed }">
      <div class="logo">
        <el-icon v-if="!appStore.sidebarCollapsed" :size="24"><Reading /></el-icon>
        <span v-if="!appStore.sidebarCollapsed">图书管理</span>
      </div>
      <el-menu
        :default-active="activeMenu"
        :collapse="appStore.sidebarCollapsed"
        router
        background-color="#304156"
        text-color="#bfcbd9"
        active-text-color="#409eff"
      >
        <el-menu-item
          v-for="menu in adminMenus"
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
          <el-icon :size="20" @click="appStore.toggleSidebar" style="cursor: pointer">
            <Fold v-if="!appStore.sidebarCollapsed" />
            <Expand v-else />
          </el-icon>
          <span class="breadcrumb">首页 / {{ route.meta.title }}</span>
        </div>
        <div class="navbar-right">
          <span class="username">{{ userStore.userInfo?.username }}</span>
          <el-dropdown @command="handleLogout">
            <el-button type="primary" size="small">
              退出登录<el-icon class="el-icon--right"><ArrowDown /></el-icon>
            </el-button>
            <template #dropdown>
              <el-dropdown-menu>
                <el-dropdown-item>退出登录</el-dropdown-item>
              </el-dropdown-menu>
            </template>
          </el-dropdown>
        </div>
      </header>
      <main class="app-main">
        <router-view></router-view>
      </main>
    </div>
  </div>
</template>

<style scoped>
.admin-layout {
  display: flex;
  height: 100vh;
  overflow: hidden;
}

.sidebar {
  width: 200px;
  background-color: #304156;
  transition: width 0.3s;
  display: flex;
  flex-direction: column;
}

.sidebar.collapsed {
  width: 64px;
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

.sidebar.collapsed .logo span {
  display: none;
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
  gap: 15px;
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
