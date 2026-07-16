<script setup lang="ts">
import { ref, onMounted } from 'vue'
import { ElMessage, ElMessageBox } from 'element-plus'
import { getAdminBooks, createBook, updateBook, deleteBook, getBookOptions } from '@/services/modules/admin'
import type { Book } from '@/services/types'

const tableData = ref<Book[]>([])
const loading = ref(false)
const total = ref(0)
const currentPage = ref(1)
const pageSize = ref(10)
const keyword = ref('')
const status = ref<number | undefined>(undefined)
const selectedIds = ref<number[]>([])

const dialogVisible = ref(false)
const dialogTitle = ref('新增图书')
const formData = ref<any>({
  id: 0,
  title: '',
  isbn: '',
  cover_url: '',
  description: '',
  publisher_id: undefined,
  category_id: undefined,
  author_ids: [],
  price: 0,
  score: 0
})

const options = ref({
  publishers: [] as any[],
  categories: [] as any[],
  authors: [] as any[]
})

const statusOptions = [
  { label: '已借出', value: 0 },
  { label: '未借出', value: 1 },
  { label: '挂失', value: 2 }
]

const loadData = async () => {
  loading.value = true
  try {
    const res = await getAdminBooks({
      page: currentPage.value,
      size: pageSize.value,
      keyword: keyword.value,
      status: status.value
    })
    tableData.value = res.items
    total.value = res.total
  } catch (error) {
    ElMessage.error('获取数据失败')
  } finally {
    loading.value = false
  }
}

const loadOptions = async () => {
  try {
    options.value = await getBookOptions()
  } catch (error) {
    console.error('获取选项失败:', error)
  }
}

const handleSearch = () => {
  currentPage.value = 1
  loadData()
}

const handleReset = () => {
  keyword.value = ''
  status.value = undefined
  currentPage.value = 1
  loadData()
}

const handleAdd = async () => {
  await loadOptions()
  dialogTitle.value = '新增图书'
  formData.value = {
    id: 0,
    title: '',
    isbn: '',
    cover_url: '',
    description: '',
    publisher_id: undefined,
    category_id: undefined,
    author_ids: [],
    price: 0,
    score: 0
  }
  dialogVisible.value = true
}

const handleEdit = async (row: Book) => {
  await loadOptions()
  dialogTitle.value = '编辑图书'
  formData.value = {
    id: row.book_id,
    title: row.title,
    isbn: row.isbn,
    cover_url: row.cover_url || '',
    description: row.description || '',
    publisher_id: row.publisher?.id,
    category_id: row.category?.id,
    author_ids: row.authors?.map(a => a.id) || [],
    price: row.price,
    score: row.score
  }
  dialogVisible.value = true
}

const handleDelete = async (id: number) => {
  try {
    await ElMessageBox.confirm('确定删除该图书吗？', '提示', { type: 'warning' })
    await deleteBook(id)
    ElMessage.success('删除成功')
    loadData()
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('删除失败')
    }
  }
}

const handleBatchDelete = async () => {
  if (selectedIds.value.length === 0) {
    ElMessage.warning('请选择要删除的数据')
    return
  }
  try {
    await ElMessageBox.confirm(`确定删除选中的 ${selectedIds.value.length} 条数据吗？`, '提示', { type: 'warning' })
    await Promise.all(selectedIds.value.map(id => deleteBook(id)))
    ElMessage.success('删除成功')
    selectedIds.value = []
    loadData()
  } catch (error) {
    if (error !== 'cancel') {
      ElMessage.error('删除失败')
    }
  }
}

const handleSave = async () => {
  if (!formData.value.title || !formData.value.isbn) {
    ElMessage.warning('请填写完整信息')
    return
  }
  try {
    if (formData.value.id) {
      await updateBook(formData.value.id, formData.value)
      ElMessage.success('更新成功')
    } else {
      await createBook(formData.value)
      ElMessage.success('新增成功')
    }
    dialogVisible.value = false
    loadData()
  } catch (error) {
    ElMessage.error('保存失败')
  }
}

onMounted(() => {
  loadData()
})
</script>

<template>
  <div class="crud-page">
    <el-card>
      <el-form :inline="true">
        <el-form-item>
          <el-input v-model="keyword" placeholder="请输入书名" clearable />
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
        <el-form-item>
          <el-button type="success" @click="handleAdd">新增</el-button>
          <el-button type="danger" @click="handleBatchDelete">删除选中</el-button>
        </el-form-item>
      </el-form>

      <el-table v-loading="loading" :data="tableData" @selection-change="val => selectedIds = val.map((v: any) => v.id)">
        <el-table-column type="selection" width="55" />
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
        <el-table-column label="状态" width="100">
          <template #default="{ row }">
            <el-tag :type="row.status === 0 ? 'success' : row.status === 1 ? 'warning' : 'danger'">
              {{ statusOptions.find(s => s.value === row.status)?.label }}
            </el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作" width="150" fixed="right">
          <template #default="{ row }">
            <el-button type="primary" size="small" @click="handleEdit(row)">编辑</el-button>
            <el-button type="danger" size="small" @click="handleDelete(row.book_id)">删除</el-button>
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

    <el-dialog v-model="dialogVisible" :title="dialogTitle" width="600px">
      <el-form label-width="100px">
        <el-form-item label="书名">
          <el-input v-model="formData.title" placeholder="请输入书名" />
        </el-form-item>
        <el-form-item label="ISBN">
          <el-input v-model="formData.isbn" placeholder="请输入ISBN" />
        </el-form-item>
        <el-form-item label="封面URL">
          <el-input v-model="formData.cover_url" placeholder="请输入封面图片URL" />
        </el-form-item>
        <el-form-item label="出版社">
          <el-select v-model="formData.publisher_id" placeholder="请选择出版社" style="width: 100%">
            <el-option v-for="item in options.publishers" :key="item.id" :label="item.name" :value="item.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="分类">
          <el-select v-model="formData.category_id" placeholder="请选择分类" style="width: 100%">
            <el-option v-for="item in options.categories" :key="item.id" :label="item.name" :value="item.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="作者">
          <el-select v-model="formData.author_ids" multiple placeholder="请选择作者" style="width: 100%">
            <el-option v-for="item in options.authors" :key="item.id" :label="item.name" :value="item.id" />
          </el-select>
        </el-form-item>
        <el-form-item label="价格">
          <el-input-number v-model="formData.price" :min="0" :precision="2" style="width: 100%" />
        </el-form-item>
        <el-form-item label="评分">
          <el-input-number v-model="formData.score" :min="0" :max="10" :precision="1" style="width: 100%" />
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
