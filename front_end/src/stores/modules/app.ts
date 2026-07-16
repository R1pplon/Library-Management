import { defineStore } from 'pinia'
import { ref } from 'vue'

export const useAppStore = defineStore('app', () => {
  // 侧边栏折叠状态
  const sidebarCollapsed = ref(false)

  // 设备类型
  const device = ref<'mobile' | 'desktop'>('desktop')

  // 切换侧边栏
  const toggleSidebar = () => {
    sidebarCollapsed.value = !sidebarCollapsed.value
  }

  // 设置设备类型
  const setDevice = (type: 'mobile' | 'desktop') => {
    device.value = type
    // 移动端默认折叠侧边栏
    if (type === 'mobile') {
      sidebarCollapsed.value = true
    }
  }

  return {
    sidebarCollapsed,
    device,
    toggleSidebar,
    setDevice
  }
})
