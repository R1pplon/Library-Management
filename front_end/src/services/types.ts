// API 通用类型定义

export interface ApiResponse<T = any> {
  code: number
  msg: string
  data: T
}

export interface PaginationParams {
  page?: number
  size?: number
}

export interface PaginationResponse<T> {
  total: number
  items: T[]
}

export interface User {
  user_id: number
  username: string
  email: string
  description?: string
  status: number
  register_time: string
  last_login_time: string
  role?: Role
}

export interface Role {
  role_id: number
  role_name: string
  role_desc?: string
}

export interface Book {
  book_id: number
  title: string
  isbn: string
  cover_url?: string
  description?: string
  price: number
  score: number
  status: number
  authors?: Author[]
  publisher?: Publisher
  category?: Category
  create_time?: string
}

export interface Author {
  id: number
  name: string
  description?: string
}

export interface Publisher {
  id: number
  name: string
  create_time?: string
}

export interface Category {
  id: number
  name: string
  description?: string
}

export interface Notice {
  notice_id: number
  title: string
  content: string
  publish_time?: string
  create_time?: string
}

export interface BorrowRecord {
  id: number
  user?: User
  book: Book
  borrow_time: string
  due_time: string
  return_time?: string
  status: number
}

export interface AuditLog {
  id: number
  user?: User
  action: string
  description?: string
  ip_address?: string
  create_time: string
}

export interface DashboardStats {
  publisher_stats: { name: string; count: number }[]
  book_status_pie: { value: number; name: string }[]
  category_stats: { name: string; count: number }[]
  borrow_top10: { title: string; count: number }[]
  score_top10: { title: string; score: number }[]
}

export interface SystemMonitor {
  cpu: { percent: number; count: number }
  memory: { total: number; used: number; percent: number }
  disk: { device: string; total: number; used: number; percent: number }[]
}

export interface LoginParams {
  username: string
  password: string
}

export interface RegisterParams {
  username: string
  password: string
  email: string
}

export interface LoginResponse {
  user_info: User
}

export interface CreateBookParams {
  title: string
  isbn: string
  cover_url?: string
  description?: string
  publisher_id: number
  category_id: number
  author_ids: number[]
  price: number
  score: number
}

export interface UpdateUserParams {
  email?: string
  description?: string
  role_id?: number
}

export interface CreateUserParams extends LoginParams {
  email: string
  role_id?: number
}

export interface BookOptions {
  publishers: Publisher[]
  categories: Category[]
  authors: Author[]
}
