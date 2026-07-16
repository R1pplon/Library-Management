// 对话框管理 composable
import { ref } from 'vue'

export function useDialog() {
  const visible = ref(false)
  const loading = ref(false)

  const open = () => {
    visible.value = true
  }

  const close = () => {
    visible.value = false
    loading.value = false
  }

  return {
    visible,
    loading,
    open,
    close
  }
}
