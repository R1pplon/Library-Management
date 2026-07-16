<script setup lang="ts">
import { useUserStore } from '@/stores'
import { ref, onMounted, reactive } from 'vue'
import { ElMessage } from 'element-plus'
import { updateProfile } from '@/services/modules/user'

const userStore = useUserStore()

const form = reactive({
  username: '',
  email: '',
  description: ''
})

const loading = ref(false)

onMounted(() => {
  const userInfo = userStore.userInfo
  if (userInfo) {
    form.username = userInfo.username
    form.email = userInfo.email || ''
    form.description = userInfo.description || ''
  }
})

const handleUpdate = async () => {
  loading.value = true
  try {
    await updateProfile({
      email: form.email,
      description: form.description
    })
    ElMessage.success('修改成功')
    // 刷新用户信息
    await userStore.getUserInfo()
  } catch (error) {
    ElMessage.error('修改失败')
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div class="profile-page">
    <el-card>
      <template #header>
        <span>个人中心</span>
      </template>
      <el-form :model="form" label-width="100px" style="max-width: 500px">
        <el-form-item label="用户名">
          <el-input v-model="form.username" disabled />
        </el-form-item>
        <el-form-item label="邮箱">
          <el-input v-model="form.email" placeholder="请输入邮箱" />
        </el-form-item>
        <el-form-item label="描述">
          <el-input
            v-model="form.description"
            type="textarea"
            :rows="3"
            placeholder="请输入个人描述"
          />
        </el-form-item>
        <el-form-item label="注册时间">
          <el-input :value="userStore.userInfo?.register_time" disabled />
        </el-form-item>
        <el-form-item label="最后登录">
          <el-input :value="userStore.userInfo?.last_login_time" disabled />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" :loading="loading" @click="handleUpdate">
            保存修改
          </el-button>
        </el-form-item>
      </el-form>
    </el-card>
  </div>
</template>

<style scoped>
.profile-page {
  max-width: 800px;
}
</style>
