// src/stores/modules/user.ts
import { defineStore } from 'pinia'
import { ref } from 'vue'
import type { User } from '@/services/types'
import * as authApi from '@/services/modules/auth'

export const useUserStore = defineStore('user', () => {
  // 用户信息
  const userInfo = ref<User | null>(null)
  const isLogin = ref(false)

  // 登录
  const login = async (data: { username: string; password: string }) => {
    try {
      const res = await authApi.login(data)
      userInfo.value = res.user_info
      isLogin.value = true
      // 持久化到 localStorage
      localStorage.setItem('userInfo', JSON.stringify(res.user_info))
      localStorage.setItem('isLogin', 'true')
      return true
    } catch (error) {
      return false
    }
  }

  // 登出
  const logout = async () => {
    try {
      await authApi.logout()
    } catch (error) {
      console.error('登出请求失败:', error)
    } finally {
      userInfo.value = null
      isLogin.value = false
      localStorage.removeItem('userInfo')
      localStorage.removeItem('isLogin')
    }
  }

  // 获取用户信息
  const getUserInfo = async () => {
    try {
      const res = await authApi.getCurrentUser()
      userInfo.value = res
      isLogin.value = true
      localStorage.setItem('userInfo', JSON.stringify(res))
      localStorage.setItem('isLogin', 'true')
      return res
    } catch (error) {
      return null
    }
  }

  // 从 localStorage 恢复登录状态
  const restoreLogin = () => {
    const savedUserInfo = localStorage.getItem('userInfo')
    const savedLogin = localStorage.getItem('isLogin')
    if (savedUserInfo && savedLogin === 'true') {
      userInfo.value = JSON.parse(savedUserInfo)
      console.log('恢复登录状态:', userInfo.value)
      isLogin.value = true
    }
  }

  // 判断是否是管理员
  const isAdmin = () => {
    if (!userInfo.value?.roles) {
      console.log('用户角色列表为空')
      return false
    }
    console.log('用户角色列表:')
    console.log(userInfo.value.roles)
    return userInfo.value.roles.some(role => role.role_name === 'ADMIN')
  }

  return {
    userInfo,
    isLogin,
    login,
    logout,
    getUserInfo,
    restoreLogin,
    isAdmin
  }
})
