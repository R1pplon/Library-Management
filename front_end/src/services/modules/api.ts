import request from '../request'
import type {
  PaginationParams,
  PaginationResponse,
  Book,
  Notice
} from '../types'

// 图书列表
export const getBooks = (params: PaginationParams & { keyword?: string; category_id?: number } = {}) => {
  return request.get<any, PaginationResponse<Book>>('/api/books', { params })
}

// 图书详情
export const getBookDetail = (id: number) => {
  return request.get<any, Book>(`/api/books/${id}`)
}

// 最新公告
export const getLatestNotices = () => {
  return request.get<any, Notice[]>('/api/notices/latest')
}

// 公告列表
export const getNotices = (params: PaginationParams & { keyword?: string } = {}) => {
  return request.get<any, PaginationResponse<Notice>>('/api/notices', { params })
}

// 出版社列表
export const getPublishers = (params: PaginationParams & { keyword?: string } = {}) => {
  return request.get<any, PaginationResponse<any>>('/publishers', { params })
}

// 作者列表
export const getAuthors = (params: PaginationParams & { keyword?: string } = {}) => {
  return request.get<any, PaginationResponse<any>>('/authors', { params })
}

// 分类列表
export const getCategories = (params: PaginationParams & { keyword?: string } = {}) => {
  return request.get<any, PaginationResponse<any>>('/categories', { params })
}
