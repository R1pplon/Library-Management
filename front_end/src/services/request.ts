import axios, { type AxiosInstance, type AxiosError, type InternalAxiosRequestConfig } from 'axios'
import { ElMessage } from 'element-plus'
import type { ApiResponse } from './types'

// 创建 Axios 实例
const request: AxiosInstance = axios.create({
  baseURL: import.meta.env.VITE_APP_BASE_API,
  timeout: 10000,
  headers: {
    'Content-Type': 'application/json'
  },
  withCredentials: true // 携带 Cookie
})

// 请求拦截器
request.interceptors.request.use(
  (config: InternalAxiosRequestConfig) => {
    // 添加时间戳防止缓存
    if (config.method === 'get') {
      config.params = {
        ...config.params,
        _t: Date.now()
      }
    }
    return config
  },
  (error: AxiosError) => {
    return Promise.reject(error)
  }
)

// 响应拦截器
request.interceptors.response.use(
  (response) => {
    const res = response.data as ApiResponse

    // 业务成功
    if (res.code === 200 || res.code === 201) {
      return res.data
    }

    // 业务错误
    ElMessage.error(res.msg || '操作失败')
    return Promise.reject(new Error(res.msg || 'Error'))
  },
  (error: AxiosError) => {
    if (!error.response) {
      ElMessage.error('网络错误，请检查网络连接')
      return Promise.reject(error)
    }

    const status = error.response.status
    const res = error.response.data as ApiResponse

    switch (status) {
      case 401:
        ElMessage.error(res.msg || '登录已失效，请重新登录')
        // 清除用户信息并跳转登录页
        localStorage.removeItem('userInfo')
        localStorage.removeItem('isLogin')
        window.location.href = '/login'
        break
      case 403:
        ElMessage.error(res.msg || '无权限访问')
        break
      case 404:
        ElMessage.error(res.msg || '请求的资源不存在')
        break
      case 500:
        ElMessage.error(res.msg || '服务器错误')
        break
      default:
        ElMessage.error(res.msg || `请求失败 (${status})`)
    }

    return Promise.reject(error)
  }
)

export default request
