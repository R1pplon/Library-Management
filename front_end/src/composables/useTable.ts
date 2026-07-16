// 表格数据管理 composable
import { ref, reactive, onMounted } from 'vue'
import type { PaginationResponse } from '@/services/types'

export function useTable<T>(fetchFn: (params: any) => Promise<PaginationResponse<T>>) {
  const loading = ref(false)
  const tableData = ref<T[]>([])
  const total = ref(0)
  const currentPage = ref(1)
  const pageSize = ref(10)
  const queryParams = reactive<any>({})

  const loadData = async () => {
    loading.value = true
    try {
      const res = await fetchFn({
        ...queryParams,
        page: currentPage.value,
        size: pageSize.value
      })
      tableData.value = res.items || []
      total.value = res.total || 0
    } catch (error) {
      console.error('加载数据失败:', error)
    } finally {
      loading.value = false
    }
  }

  const handleSearch = () => {
    currentPage.value = 1
    loadData()
  }

  const handleReset = () => {
    Object.keys(queryParams).forEach(key => {
      queryParams[key] = undefined
    })
    currentPage.value = 1
    loadData()
  }

  const handlePageChange = (page: number, size: number) => {
    currentPage.value = page
    pageSize.value = size
    loadData()
  }

  const refresh = () => {
    loadData()
  }

  onMounted(() => {
    loadData()
  })

  return {
    loading,
    tableData,
    total,
    currentPage,
    pageSize,
    queryParams,
    loadData,
    handleSearch,
    handleReset,
    handlePageChange,
    refresh
  }
}
