// Element Plus 全局类型声明
declare global {
  const ElMessage: {
    success: (message: string) => void
    warning: (message: string) => void
    error: (message: string) => void
    info: (message: string) => void
  }
  const ElMessageBox: {
    confirm: (message: string, title?: string, options?: any) => Promise<any>
    alert: (message: string, title?: string, options?: any) => Promise<any>
    prompt: (message: string, title?: string, options?: any) => Promise<any>
  }
}

export {}
