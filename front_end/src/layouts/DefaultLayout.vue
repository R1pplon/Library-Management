<script setup lang="ts">
import { useUserStore } from '@/stores'
import { useRouter } from 'vue-router'
import { ref, onMounted } from 'vue'

const userStore = useUserStore()
const router = useRouter()
const showNoticeDialog = ref(false)
const currentNotice = ref<any>(null)

const latestNotices = ref<any[]>([])

onMounted(async () => {
  try {
    const { getLatestNotices } = await import('@/services/modules/api')
    latestNotices.value = await getLatestNotices()
  } catch (error) {
    console.error('获取公告失败:', error)
  }
})

const handleLogout = async () => {
  await userStore.logout()
  router.push('/login')
}

const viewNotice = (notice: any) => {
  currentNotice.value = notice
  showNoticeDialog.value = true
}
</script>

<template>
  <div class="default-layout">
    <header class="header">
      <div class="header-left">
        <h1>图书管理系统</h1>
      </div>
      <div class="header-right">
        <span class="user-info">{{ userStore.userInfo?.username }}</span>
        <el-button @click="() => router.push('/profile')" size="small">个人中心</el-button>
        <el-button @click="handleLogout" type="danger" size="small">退出登录</el-button>
      </div>
    </header>
    <main class="main">
      <router-view></router-view>
    </main>

    <!-- 公告详情弹窗 -->
    <el-dialog v-model="showNoticeDialog" title="公告详情" width="500px">
      <div v-if="currentNotice">
        <h2>{{ currentNotice.title }}</h2>
        <p class="notice-content">{{ currentNotice.content }}</p>
        <p class="notice-time">{{ currentNotice.publish_time || currentNotice.create_time }}</p>
      </div>
    </el-dialog>
  </div>
</template>

<style scoped>
.default-layout {
  min-height: 100vh;
  background: #f5f5f5;
}

.header {
  background: #409eff;
  color: white;
  padding: 0 20px;
  height: 60px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  box-shadow: 0 2px 8px rgba(0, 0, 0, 0.1);
}

.header-left h1 {
  margin: 0;
  font-size: 20px;
  font-weight: 500;
}

.header-right {
  display: flex;
  align-items: center;
  gap: 10px;
}

.user-info {
  margin-right: 10px;
}

.main {
  padding: 20px;
  max-width: 1200px;
  margin: 0 auto;
}

.notice-content {
  line-height: 1.8;
  margin: 20px 0;
  color: #333;
}

.notice-time {
  color: #999;
  font-size: 14px;
  text-align: right;
}
</style>
