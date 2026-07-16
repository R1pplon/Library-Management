<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { getAdminBorrows, confirmReturn, markLoss } from '@/services/modules/admin'
import type { BorrowRecord } from '@/services/types'

const tableData = ref<BorrowRecord[]>([])
const loading = ref(false)
const total = ref(0)
const currentPage = ref(1)
const pageSize = ref(10)
const status = ref<number | undefined>(undefined)
const keyword = ref('')

const statusOptions = [
  { label: '未到期', value: 0 },
  { label: '逾期', value: 1 },
  { label: '已归还', value: 2 }
]

const loadData = async () => {
  loading.value = true
  try {
    const res = await getAdminBorrows({
      page: currentPage.value,
      size: pageSize.value,
      status: status.value,
      username: keyword.value
    })
    tableData.value = res.items
    total.value = res.total
  } catch (error) {
    ElMessage.error('获取数据失败')
  } finally {
    loading.value = false
  }
}

const handleSearch = () => {
  currentPage.value = 1
  loadData()
}

const handleReset = () => {
  status.value = undefined
  keyword.value = ''
  currentPage.value = 1
  loadData()
}

const handleReturn = async (id: number) => {
  try {
    await ElMessageBox.confirm('确定确认归还吗？', '提示', { type: 'warning' })
    await confirmReturn(id)
    ElMessage.success('归还成功')
    loadData()
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('操作失败')
    }
  }
}

const handleLoss = async (id: number) => {
  try {
    await ElMessageBox.confirm('确定标记挂失吗？', '提示', { type: 'warning' })
    await markLoss(id)
    ElMessage.success('已标记挂失')
    loadData()
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('操作失败')
    }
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
          <el-select v-model="status" placeholder="请选择状态" clearable>
            <el-option v-for="item in statusOptions" :key="item.value" :label="item.label" :value="item.value" />
          </el-select>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="handleSearch">查询</el-button>
          <el-button @click="handleReset">重置</el-button>
        </el-form-item>
      </el-form>

      <el-table v-loading="loading" :data="tableData">
        <el-table-column prop="id" label="ID" width="80" />
        <el-table-column label="借阅用户" width="120">
          <template #default="{ row }">{{ row.user?.username }}</template>
        </el-table-column>
        <el-table-column label="书名" width="200">
          <template #default="{ row }">{{ row.book.title }}</template>
        </el-table-column>
        <el-table-column prop="borrow_time" label="借阅时间" width="180" />
        <el-table-column prop="due_time" label="应还时间" width="180" />
        <el-table-column prop="return_time" label="归还时间" width="180" />
        <el-table-column label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="row.status === 0 ? 'success' : row.status === 1 ? 'danger' : 'info'">
              {{ statusOptions.find(s => s.value === row.status)?.label }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="200" fixed="right">
          <template #default="{ row }">
            <el-button
              v-if="row.status !== 2"
              type="primary"
              size="small"
              @click="handleReturn(row.record_id)"
            >
              归还
            </el-button>
            <el-button
              v-if="row.status !== 2"
              type="danger"
              size="small"
              @click="handleLoss(row.record_id)"
            >
              挂失
            </el-button>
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
