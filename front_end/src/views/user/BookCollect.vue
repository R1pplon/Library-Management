<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { getMyCollects, removeCollect } from '@/services/modules/user'

const tableData = ref<any[]>([])
const loading = ref(false)
const total = ref(0)
const currentPage = ref(1)
const pageSize = ref(10)
const keyword = ref('')
const selectedIds = ref<number[]>([])

const loadData = async () => {
  loading.value = true
  try {
    const res = await getMyCollects({
      page: currentPage.value,
      size: pageSize.value,
      keyword: keyword.value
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
  keyword.value = ''
  currentPage.value = 1
  loadData()
}

const handleRemove = async (id: number) => {
  try {
    await ElMessageBox.confirm('确定取消收藏吗？', '提示', { type: 'warning' })
    await removeCollect(id)
    ElMessage.success('已取消收藏')
    loadData()
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('操作失败')
    }
  }
}

const handleBatchRemove = async () => {
  if (selectedIds.value.length === 0) {
    ElMessage.warning('请选择要删除的数据')
    return
  }
  try {
    await ElMessageBox.confirm(`确定取消选中的 ${selectedIds.value.length} 条收藏吗？`, '提示', { type: 'warning' })
    await Promise.all(selectedIds.value.map(id => removeCollect(id)))
    ElMessage.success('已取消收藏')
    selectedIds.value = []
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
  <div class="book-collect">
    <el-card>
      <el-form :inline="true">
        <el-form-item>
          <el-input v-model="keyword" placeholder="请输入书名或作者" clearable />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="handleSearch">查询</el-button>
          <el-button @click="handleReset">重置</el-button>
        </el-form-item>
        <el-form-item>
          <el-button type="danger" @click="handleBatchRemove">删除选中</el-button>
        </el-form-item>
      </el-form>

      <el-table v-loading="loading" :data="tableData" @selection-change="val => selectedIds = val.map((v: any) => v.id)">
        <el-table-column type="selection" width="55" />
        <el-table-column prop="id" label="ID" width="80" />
        <el-table-column label="图片" width="100">
          <template #default="{ row }">
            <el-image
              v-if="row.book.cover_url"
              :src="row.book.cover_url"
              style="width: 60px; height: 80px"
              fit="cover"
              :preview-src-list="[row.book.cover_url]"
            />
            <span v-else>-</span>
          </template>
        </el-table-column>
        <el-table-column label="书名">
          <template #default="{ row }">{{ row.book.title }}</template>
        </el-table-column>
        <el-table-column label="出版社" width="150">
          <template #default="{ row }">{{ row.book.publisher?.name }}</template>
        </el-table-column>
        <el-table-column label="作者" width="150">
          <template #default="{ row }">{{ row.book.authors?.map(a => a.name).join(', ') }}</template>
        </el-table-column>
        <el-table-column label="价格" width="80">
          <template #default="{ row }">¥{{ row.book.price }}</template>
        </el-table-column>
        <el-table-column prop="collect_time" label="收藏时间" width="180" />
        <el-table-column label="操作" width="120" fixed="right">
          <template #default="{ row }">
            <el-button type="danger" size="small" @click="handleRemove(row.collect_id)">
              取消收藏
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
.book-collect {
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
