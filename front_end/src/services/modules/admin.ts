import request from '../request'
import type {
  ApiResponse,
  PaginationParams,
  PaginationResponse,
  User,
  Book,
  Role,
  BorrowRecord,
  Notice,
  AuditLog,
  DashboardStats,
  SystemMonitor,
  CreateUserParams,
  UpdateUserParams,
  CreateBookParams,
  BookOptions
} from '../types'

// ============ 用户管理 ============

// 用户列表
export const getUsers = (params: PaginationParams & { keyword?: string } = {}) => {
  return request.get<any, PaginationResponse<User>>('/admin/users', { params })
}

// 新增用户
export const createUser = (data: CreateUserParams) => {
  return request.post<any, ApiResponse>('/admin/users', data)
}

// 编辑用户
export const updateUser = (id: number, data: UpdateUserParams) => {
  return request.put<any, ApiResponse>(`/admin/users/${id}`, data)
}

// 删除用户
export const deleteUser = (id: number) => {
  return request.delete<any, ApiResponse>(`/admin/users/${id}`)
}

// 禁用用户
export const disableUser = (id: number) => {
  return request.post<any, ApiResponse>(`/admin/users/${id}/disable`)
}

// 启用用户
export const enableUser = (id: number) => {
  return request.post<any, ApiResponse>(`/admin/users/${id}/enable`)
}

// 获取角色列表
export const getRoles = () => {
  return request.get<any, Role[]>('/admin/users/roles')
}

// ============ 图书管理 ============

// 管理员图书列表
export const getAdminBooks = (params: PaginationParams & { keyword?: string; status?: number } = {}) => {
  return request.get<any, PaginationResponse<Book>>('/admin/books', { params })
}

// 新增图书
export const createBook = (data: CreateBookParams) => {
  return request.post<any, ApiResponse>('/admin/books', data)
}

// 编辑图书
export const updateBook = (id: number, data: Partial<CreateBookParams>) => {
  return request.put<any, ApiResponse>(`/admin/books/${id}`, data)
}

// 删除图书
export const deleteBook = (id: number) => {
  return request.delete<any, ApiResponse>(`/admin/books/${id}`)
}

// 获取图书管理选项
export const getBookOptions = () => {
  return request.get<any, BookOptions>('/admin/books/options')
}

// ============ 出版社管理 ============

// 出版社列表
export const getPublishers = (params: PaginationParams & { keyword?: string } = {}) => {
  return request.get<any, PaginationResponse<any>>('/publishers', { params })
}

// 新增出版社
export const createPublisher = (data: { name: string }) => {
  return request.post<any, ApiResponse>('/publishers', data)
}

// 编辑出版社
export const updatePublisher = (id: number, data: { name: string }) => {
  return request.put<any, ApiResponse>(`/publishers/${id}`, data)
}

// 删除出版社
export const deletePublisher = (id: number) => {
  return request.delete<any, ApiResponse>(`/publishers/${id}`)
}

// ============ 作者管理 ============

// 作者列表
export const getAuthors = (params: PaginationParams & { keyword?: string } = {}) => {
  return request.get<any, PaginationResponse<any>>('/authors', { params })
}

// 新增作者
export const createAuthor = (data: { name: string; description?: string }) => {
  return request.post<any, ApiResponse>('/authors', data)
}

// 编辑作者
export const updateAuthor = (id: number, data: { name: string; description?: string }) => {
  return request.put<any, ApiResponse>(`/authors/${id}`, data)
}

// 删除作者
export const deleteAuthor = (id: number) => {
  return request.delete<any, ApiResponse>(`/authors/${id}`)
}

// ============ 分类管理 ============

// 分类列表
export const getCategories = (params: PaginationParams & { keyword?: string } = {}) => {
  return request.get<any, PaginationResponse<any>>('/categories', { params })
}

// 新增分类
export const createCategory = (data: { name: string; description?: string }) => {
  return request.post<any, ApiResponse>('/categories', data)
}

// 编辑分类
export const updateCategory = (id: number, data: { name: string; description?: string }) => {
  return request.put<any, ApiResponse>(`/categories/${id}`, data)
}

// 删除分类
export const deleteCategory = (id: number) => {
  return request.delete<any, ApiResponse>(`/categories/${id}`)
}

// ============ 借阅管理 ============

// 借阅列表
export const getAdminBorrows = (params: PaginationParams & { status?: number; username?: string } = {}) => {
  return request.get<any, PaginationResponse<BorrowRecord>>('/admin/borrows', { params })
}

// 确认归还
export const confirmReturn = (id: number) => {
  return request.post<any, ApiResponse>(`/admin/borrows/${id}/return`)
}

// 标记挂失
export const markLoss = (id: number) => {
  return request.post<any, ApiResponse>(`/admin/borrows/${id}/loss`)
}

// ============ 公告管理 ============

// 公告列表
export const getAdminNotices = (params: PaginationParams & { keyword?: string } = {}) => {
  return request.get<any, PaginationResponse<Notice>>('/admin/notices', { params })
}

// 新增公告
export const createNotice = (data: { title: string; content: string }) => {
  return request.post<any, ApiResponse>('/admin/notices', data)
}

// 编辑公告
export const updateNotice = (id: number, data: { title: string; content: string }) => {
  return request.put<any, ApiResponse>(`/admin/notices/${id}`, data)
}

// 删除公告
export const deleteNotice = (id: number) => {
  return request.delete<any, ApiResponse>(`/admin/notices/${id}`)
}

// ============ 仪表盘 ============

export const getDashboardStats = () => {
  return request.get<any, DashboardStats>('/admin/dashboard')
}

// ============ 审计日志 ============

export const getAuditLogs = (params: PaginationParams & { username?: string } = {}) => {
  return request.get<any, PaginationResponse<AuditLog>>('/admin/audit-logs', { params })
}

// ============ 系统监控 ============

export const getSystemMonitor = () => {
  return request.get<any, SystemMonitor>('/admin/system/monitor')
}
