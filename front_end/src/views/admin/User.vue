<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { getUsers, createUser, updateUser, deleteUser, disableUser, enableUser, getRoles } from '@/services/modules/admin'
import type { User } from '@/services/types'

const tableData = ref<User[]>([])
const loading = ref(false)
const total = ref(0)
const currentPage = ref(1)
const pageSize = ref(10)
const keyword = ref('')
const selectedIds = ref<number[]>([])

const dialogVisible = ref(false)
const dialogTitle = ref('新增用户')
const formData = ref({
  id: 0,
  username: '',
  password: '',
  email: '',
  description: '',
  // role:{role_desc: "系统管理员", role_id: 1, role_name: "ADMIN"}
  role_id: undefined
})

const roles = ref<any[]>([])

const statusOptions = [
  { label: '正常', value: 1 },
  { label: '禁用', value: 0 }
]

const loadData = async () => {
  loading.value = true
  try {
    const res = await getUsers({ page: currentPage.value, size: pageSize.value, keyword: keyword.value })
    tableData.value = res.items
    total.value = res.total
    console.log(res
    )
    console.log(res.items[0].role.role_name)

  } catch (error) {
    ElMessage.error('获取数据失败')
  } finally {
    loading.value = false
  }
}

const loadRoles = async () => {
  try {
    roles.value = await getRoles()
  } catch (error) {
    console.error('获取角色失败:', error)
  }
}

const handleSearch = () => {
  currentPage.value = 1
  loadData()
}

const handleReset = () => {
  keyword.value = ''
  currentPage.value = 1
  loadData()
}

const handleAdd = async () => {
  await loadRoles()
  dialogTitle.value = '新增用户'
  formData.value = { id: 0, username: '', password: '', email: '', description: '', role_id: undefined }
  dialogVisible.value = true
}

const handleEdit = async (row: User) => {
  await loadRoles()
  dialogTitle.value = '编辑用户'
  formData.value = {
    id: row.user_id,
    username: row.username,
    password: '',
    email: row.email || '',
    description: row.description || '',
    role_id: row.role?.[0]?.role_id
  }
  dialogVisible.value = true
}

const handleDelete = async (id: number) => {
  try {
    await ElMessageBox.confirm('确定删除该用户吗？', '提示', { type: 'warning' })
    await deleteUser(id)
    ElMessage.success('删除成功')
    loadData()
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('删除失败')
    }
  }
}

const handleToggleStatus = async (row: User) => {
  try {
    if (row.status === 1) {
      await disableUser(row.user_id)
      ElMessage.success('已禁用')
    } else {
      await enableUser(row.user_id)
      ElMessage.success('已启用')
    }
    loadData()
  } catch (error) {
    ElMessage.error('操作失败')
  }
}

const handleSave = async () => {
  if (!formData.value.username || !formData.value.email) {
    ElMessage.warning('请填写完整信息')
    return
  }
  try {
    if (formData.value.id) {
      await updateUser(formData.value.id, {
        email: formData.value.email,
        description: formData.value.description,
        role_id: formData.value.role_id
      })
      ElMessage.success('更新成功')
    } else {
      if (!formData.value.password) {
        ElMessage.warning('请输入密码')
        return
      }
      await createUser({
        username: formData.value.username,
        password: formData.value.password,
        email: formData.value.email,
        role_id: formData.value.role_id
      })
      ElMessage.success('新增成功')
    }
    dialogVisible.value = false
    loadData()
  } catch (error) {
    ElMessage.error('保存失败')
  }
}

onMounted(() => loadData())
</script>

<template>
  <div class="crud-page">
    <el-card>
      <el-form :inline="true">
        <el-form-item>
          <el-input v-model="keyword" placeholder="请输入用户名" clearable />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="handleSearch">查询</el-button>
          <el-button @click="handleReset">重置</el-button>
        </el-form-item>
        <el-form-item>
          <el-button type="success" @click="handleAdd">新增</el-button>
        </el-form-item>
      </el-form>

      <el-table v-loading="loading" :data="tableData">
        <el-table-column prop="id" label="ID" width="80" />
        <el-table-column prop="username" label="用户名" width="120" />
        <el-table-column prop="email" label="邮箱" width="200" />
        <el-table-column label="状态" width="80">
          <template #default="{ row }">
            <el-tag :type="row.status === 1 ? 'success' : 'danger'">
              {{ statusOptions.find(s => s.value === row.status)?.label }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="角色" width="100">
          <template #default="{ row }">
            <el-tag type="primary">{{ row.role?.role_name }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column prop="register_time" label="注册时间" width="180" />
        <el-table-column prop="last_login_time" label="最后登录" width="180" />
        <el-table-column prop="description" label="描述" />
        <el-table-column label="操作" width="200" fixed="right">
          <template #default="{ row }">
            <el-button type="primary" size="small" @click="handleEdit(row)">编辑</el-button>
            <el-button :type="row.status === 1 ? 'warning' : 'success'" size="small" @click="handleToggleStatus(row)">
              {{ row.status === 1 ? '禁用' : '启用' }}
            </el-button>
            <el-button type="danger" size="small" @click="handleDelete(row.user_id)">删除</el-button>
          </template>
        </el-table-column>
      </el-table>

      <el-pagination
        v-model:current-page="currentPage"
        v-model:page-size="pageSize"
        :total="total"
        :page-sizes="[10, 20, 50, 100]"
        layout="total, sizes, prev, pager, next, jumper"
        @current-change="loadData"
        @size-change="loadData"
        style="margin-top: 20px"
      />
    </el-card>

    <el-dialog v-model="dialogVisible" :title="dialogTitle" width="500px">
      <el-form label-width="100px">
        <el-form-item label="用户名">
          <el-input v-model="formData.username" :disabled="!!formData.id" placeholder="请输入用户名" />
        </el-form-item>
        <el-form-item v-if="!formData.id" label="密码">
          <el-input v-model="formData.password" type="password" placeholder="请输入密码" />
        </el-form-item>
        <el-form-item label="邮箱">
          <el-input v-model="formData.email" placeholder="请输入邮箱" />
        </el-form-item>
        <el-form-item label="描述">
          <el-input v-model="formData.description" type="textarea" :rows="3" placeholder="请输入描述" />
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="handleSave">确定</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<style scoped>
.crud-page {
  height: 100%;
}

.el-card {
  height: 100%;
  display: flex;
  flex-direction: column;
}

.el-card :deep(.el-card__body) {
  flex: 1;
  overflow: auto;
}
</style>
