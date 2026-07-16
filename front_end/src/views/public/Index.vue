<script setup lang="ts">
import { useUserStore } from '@/stores'
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { ElMessage } from 'element-plus'
import { getLatestNotices } from '@/services/modules/api'
import type { Notice } from '@/services/types'

const userStore = useUserStore()
const router = useRouter()

const notices = ref<Notice[]>([])
const loading = ref(false)
const showNoticeDialog = ref(false)
const currentNotice = ref<Notice | null>(null)

onMounted(async () => {
  loading.value = true
  try {
    notices.value = await getLatestNotices()
  } catch (error) {
    ElMessage.error('获取公告失败')
  } finally {
    loading.value = false
  }
})

const viewNotice = (notice: Notice) => {
  currentNotice.value = notice
  showNoticeDialog.value = true
}

const formatTime = (time: string) => {
  if (!time) return ''
  return new Date(time).toLocaleString('zh-CN')
}
</script>

<template>
  <div class="index-page">
    <el-card class="welcome-card">
      <h1>欢迎您，{{ userStore.userInfo?.username }}!</h1>
      <p class="role-info">
        角色：<el-tag type="primary">{{ userStore.userInfo?.roles?.[0]?.role_desc }}</el-tag>
      </p>
      <p class="login-time">
        登录时间：{{ formatTime(userStore.userInfo?.last_login_time || '') }}
      </p>
    </el-card>

    <el-card class="notice-card">
      <template #header>
        <div class="card-header">
          <span>系统公告</span>
          <el-tag type="info">最新5条</el-tag>
        </div>
      </template>
      <el-table :data="notices" v-loading="loading" style="width: 100%">
        <el-table-column prop="id" label="ID" width="80" />
        <el-table-column prop="title" label="标题" />
        <el-table-column prop="create_time" label="时间" width="180">
          <template #default="{ row }">
            {{ formatTime(row.create_time || row.publish_time || '') }}
          </template>
        </el-table-column>
        <el-table-column label="操作" width="100">
          <template #default="{ row }">
            <el-button type="primary" size="small" @click="viewNotice(row)">
              查看
            </el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>

    <!-- 公告详情弹窗 -->
    <el-dialog v-model="showNoticeDialog" title="公告详情" width="500px">
      <div v-if="currentNotice">
        <h2>{{ currentNotice.title }}</h2>
        <p class="notice-content">{{ currentNotice.content }}</p>
        <p class="notice-time">{{ formatTime(currentNotice.create_time || currentNotice.publish_time || '') }}</p>
      </div>
    </el-dialog>
  </div>
</template>

<style scoped>
.index-page {
  display: flex;
  flex-direction: column;
  gap: 20px;
}

.welcome-card {
  background: #409eff;
  color: white;
}

.welcome-card :deep(.el-card__body) {
  padding: 30px;
}

.welcome-card h1 {
  margin: 0 0 15px 0;
  font-size: 28px;
}

.role-info, .login-time {
  margin: 10px 0;
  font-size: 16px;
}

.card-header {
  display: flex;
  justify-content: space-between;
  align-items: center;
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
