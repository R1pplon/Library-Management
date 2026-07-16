// 表单管理 composable
import { ref } from 'vue'

export function useForm<T extends Record<string, any>>(defaultData: T) {
  const formData = ref<T>({ ...defaultData })
  const formRef = ref()
  const loading = ref(false)

  const resetForm = () => {
    formData.value = { ...defaultData }
    formRef.value?.clearValidate()
  }

  const validateForm = async () => {
    return await formRef.value?.validate()
  }

  return {
    formData,
    formRef,
    loading,
    resetForm,
    validateForm
  }
}
