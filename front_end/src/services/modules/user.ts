import request from '../request'
import type {
  ApiResponse,
  PaginationParams,
  PaginationResponse,
  BorrowRecord,
  Book,
  User
} from '../types'

// 获取个人详情
export const getProfile = () => {
  return request.get<any, User>('/user/profile')
}

// 修改个人信息
export const updateProfile = (data: { email?: string; description?: string }) => {
  return request.put<any, ApiResponse>('/user/profile', data)
}

// 我的借阅列表
export const getMyBorrows = (params: PaginationParams & { status?: number; keyword?: string } = {}) => {
  return request.get<any, PaginationResponse<BorrowRecord>>('/user/borrows', { params })
}

// 发起借阅
export const borrowBook = (book_id: number) => {
  return request.post<any, ApiResponse>('/user/borrows', { book_id })
}

// 申请归还
export const returnBook = (id: number) => {
  return request.post<any, ApiResponse>(`/user/borrows/${id}/return`)
}

// 我的收藏列表
export const getMyCollects = (params: PaginationParams & { keyword?: string } = {}) => {
  return request.get<any, PaginationResponse<{ id: number; book: Book; collect_time: string }>>('/user/collects', { params })
}

// 添加收藏
export const addCollect = (book_id: number) => {
  return request.post<any, ApiResponse>('/user/collects', { book_id })
}

// 取消收藏
export const removeCollect = (id: number) => {
  return request.delete<any, ApiResponse>(`/user/collects/${id}`)
}
