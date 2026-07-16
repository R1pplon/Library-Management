<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { getBooks, getCategories } from '@/services/modules/api'
import { borrowBook, addCollect } from '@/services/modules/user'
import type { Book } from '@/services/types'

const tableData = ref<Book[]>([])
const loading = ref(false)
const total = ref(0)
const currentPage = ref(1)
const pageSize = ref(10)
const keyword = ref('')
const categoryId = ref<number | undefined>(undefined)

const categories = ref<any[]>([])

const loadData = async () => {
  loading.value = true
  try {
    const res = await getBooks({
      page: currentPage.value,
      size: pageSize.value,
      keyword: keyword.value,
      category_id: categoryId.value
    })
    tableData.value = res.items
    total.value = res.total
  } catch (error) {
    ElMessage.error('获取数据失败')
  } finally {
    loading.value = false
  }
}

const loadCategories = async () => {
  try {
    const res = await getCategories({ page: 1, size: 100 })
    categories.value = res.items
  } catch (error) {
    console.error('获取分类失败:', error)
  }
}

const handleSearch = () => {
  currentPage.value = 1
  loadData()
}

const handleReset = () => {
  keyword.value = ''
  categoryId.value = undefined
  currentPage.value = 1
  loadData()
}

const handleBorrow = async (book: Book) => {
  try {
    await ElMessageBox.confirm(`确定借阅《${book.title}》吗？`, '提示', { type: 'warning' })
    await borrowBook(book.book_id)
    ElMessage.success('借阅成功')
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('借阅失败')
    }
  }
}

const handleCollect = async (book: Book) => {
  try {
    await addCollect(book.book_id)
    ElMessage.success('收藏成功')
  } catch (error) {
    ElMessage.error('收藏失败')
  }
}

onMounted(async () => {
  await loadCategories()
  await loadData()
})
</script>

<template>
  <div class="book-query">
    <el-card>
      <el-form :inline="true">
        <el-form-item>
          <el-input v-model="keyword" placeholder="请输入书名" clearable />
        </el-form-item>
        <el-form-item>
          <el-select v-model="categoryId" placeholder="请选择分类" clearable>
            <el-option v-for="item in categories" :key="item.id" :label="item.name" :value="item.id" />
          </el-select>
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="handleSearch">查询</el-button>
          <el-button @click="handleReset">重置</el-button>
        </el-form-item>
      </el-form>

      <el-table v-loading="loading" :data="tableData">
        <el-table-column prop="id" label="ID" width="80" />
        <el-table-column label="图片" width="100">
          <template #default="{ row }">
            <el-image
              v-if="row.cover_url"
              :src="row.cover_url"
              style="width: 60px; height: 80px"
              fit="cover"
              :preview-src-list="[row.cover_url]"
            />
            <span v-else>-</span>
          </template>
        </el-table-column>
        <el-table-column prop="title" label="书名" />
        <el-table-column prop="score" label="评分" width="80" />
        <el-table-column prop="isbn" label="ISBN" width="180" />
        <el-table-column label="出版社" width="150">
          <template #default="{ row }">{{ row.publisher?.name }}</template>
        </el-table-column>
        <el-table-column label="作者" width="150">
          <template #default="{ row }">{{ row.authors?.map(a => a.name).join(', ') }}</template>
        </el-table-column>
        <el-table-column label="分类" width="120">
          <template #default="{ row }">{{ row.category?.name }}</template>
        </el-table-column>
        <el-table-column prop="price" label="价格" width="80" />
        <el-table-column label="操作" width="200" fixed="right">
          <template #default="{ row }">
            <el-button type="primary" size="small" @click="handleCollect(row)">收藏</el-button>
            <el-button
              v-if="row.status === 0"
              type="success"
              size="small"
              @click="handleBorrow(row)"
            >
              借阅
            </el-button>
            <el-tag v-else type="info" size="small">已借出</el-tag>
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
.book-query {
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
