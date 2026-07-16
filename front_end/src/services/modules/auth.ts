import request from '../request'
import type {
  ApiResponse,
  LoginParams,
  LoginResponse,
  RegisterParams,
  User
} from '../types'

// 用户登录
export const login = (data: LoginParams) => {
  return request.post<any, LoginResponse>('/auth/login', data)
}

// 用户注册
export const register = (data: RegisterParams) => {
  return request.post<any, ApiResponse>('/auth/register', data)
}

// 用户登出
export const logout = () => {
  return request.post<any, ApiResponse>('/auth/logout')
}

// 获取当前用户
export const getCurrentUser = () => {
  return request.get<any, User>('/auth/me')
}

// 修改密码
export const changePassword = (data: { old_password: string; new_password: string }) => {
  return request.put<any, ApiResponse>('/auth/password', data)
}
