# Book Management System

## 技术栈

数据库: mysql
后端: python flask
前端: VUE3 + TypeScript + Element Plus
鉴权：JWT

## 1. 项目业务分析

该项目是一个基于 **RBAC（基于角色的访问控制）** 的图书管理系统，主要分为 **管理员** 和 **普通用户** 两种角色。系统涵盖了图书的全生命周期管理（入库、借阅、归还）、基础数据维护、数据可视化展示及系统监控。

### 核心业务模块

1. **认证与鉴权**：基于 JWT 的登录、登出及权限校验。
2. **用户中心**：管理员管理用户账户（增删改查、禁用），普通用户管理个人信息。
3. **基础资源管理**：管理员维护出版社、作者、分类等元数据。
4. **图书管理**：管理员进行图书的入库与维护；普通用户查询图书信息。
5. **借阅业务**：
    * **借阅**：用户发起借阅申请。
    * **归还/挂失**：管理员操作，更新借阅状态和图书状态。
    * **逾期管理**：系统需根据当前时间判断借阅状态（未到期/逾期）。
6. **收藏业务**：用户对感兴趣的图书进行收藏管理。
7. **公告业务**：管理员发布公告，用户/管理员在首页查看详情。
8. **数据分析**：大屏展示各类统计图表（借阅排行、库存分布等）。
9. **系统维护**：审计日志记录关键操作；系统监控服务器资源状态。

---

## 2. 接口设计

### 基本原则

| 路径前缀 | 说明 | 权限 |
|---------|------|------|
| `/auth` | 登录/注册 | 公开 |
| `/user` | 用户相关 | 所有登录用户 |
| `/admin` | 管理功能 | 仅管理员 |
| `/api` | 通用查询 | 公开/需登录 |

### 通用响应结构

```json
{
    "code": 200,
    "msg": "操作成功",
    "data": {}
}
```

* `code`: 200 表示成功，400 参数错误，401 未登录，403 无权限，500 服务器错误
* `msg`: 提示信息
* `data`: 返回的具体数据，可以是对象、数组或 null

### 2.1 认证模块

| 接口名称 | 方法 | 路径 | 描述 | 请求参数 | 响应 Data |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 用户登录 | POST | /auth/login | 用户登录获取 Token | `{ username, password }` | `{ token, user_info }` |
| 用户注册 | POST | /auth/register | 新用户注册 | `{ username, password, email }` | `{ id }` |
| 用户登出 | POST | /auth/logout | 用户登出 | Header: Authorization | `null` |
| 获取当前用户 | GET | /auth/me | 获取当前登录用户信息 | Header: Authorization | `{ id, username, is_admin, ... }` |
| 修改密码 | PUT | /auth/password | 修改当前用户密码 | `{ old_password, new_password }` | `null` |

**响应示例：**

```json
{
    "code": 200,
    "msg": "登录成功",
    "data": {
        "token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
        "user_info": {
            "id": 1,
            "username": "admin",
            "is_admin": true,
            "email": "admin@example.com"
        }
    }
}
```

### 2.2 用户模块（通用）

| 接口名称 | 方法 | 路径 | 描述 | 请求参数 | 响应 Data |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 个人详情 | GET | /user/profile | 获取当前用户详细信息 | - | 见下方 JSON |
| 修改个人信息 | PUT | /user/profile | 修改个人信息 | `{ email, description }` | `null` |
| 我的借阅 | GET | /user/borrows | 我的借阅记录 | `page, size, status` | 见下方 JSON |
| 发起借阅 | POST | /user/borrows | 发起借阅申请 | `{ book_id }` | `{ id }` |
| 我的收藏 | GET | /user/collects | 我的收藏列表 | `page, size, keyword` | 见下方 JSON |
| 添加收藏 | POST | /user/collects | 添加收藏 | `{ book_id }` | `{ id }` |
| 取消收藏 | DELETE | /user/collects/{id} | 取消单个收藏 | - | `null` |
| 申请归还 | POST | /user/borrows/{id}/return | 申请归还图书 | - | `null` |

**个人详情响应 Data 示例：**

```json
{
    "id": 1,
    "username": "zhangsan",
    "email": "zhangsan@example.com",
    "description": "图书爱好者",
    "status": 1,
    "register_time": "2024-01-15T10:30:00",
    "last_login_time": "2024-12-28T15:20:00",
    "roles": [
        { "id": 2, "role_name": "USER", "role_desc": "普通用户" }
    ]
}
```

**我的借阅响应 Data 示例：**

```json
{
    "total": 15,
    "items": [
        {
            "id": 101,
            "book": {
                "id": 1,
                "title": "Python编程从入门到实践",
                "cover_url": "https://example.com/covers/1.jpg",
                "isbn": "9787115428028",
                "authors": [
                    { "id": 1, "name": "Eric Matthes" }
                ],
                "score": 9.2
            },
            "borrow_time": "2024-12-01T10:00:00",
            "due_time": "2024-12-31T10:00:00",
            "return_time": null,
            "status": 0
        }
    ]
}
```

**参数说明：**
* `status`: 借阅状态筛选（0-未到期，1-逾期，2-已归还，不传则查询所有）
* `borrow_record.status`: 0-未到期, 1-逾期, 2-已归还

**我的收藏响应 Data 示例：**

```json
{
    "total": 8,
    "items": [
        {
            "id": 201,
            "book": {
                "id": 5,
                "title": "三体",
                "cover_url": "https://example.com/covers/5.jpg",
                "isbn": "9787536692930",
                "authors": [
                    { "id": 3, "name": "刘慈欣" }
                ],
                "score": 9.6,
                "price": 59.00
            },
            "collect_time": "2024-12-10T14:30:00"
        }
    ]
}
```

**参数说明：**
* `keyword`: 搜索关键词，匹配图书标题或作者名称
* 收藏列表按 `collect_time` 倒序排列

### 2.3 管理员模块

#### 2.3.1 用户管理

| 接口名称 | 方法 | 路径 | 描述 | 请求参数 | 响应 Data |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 用户列表 | GET | /admin/users | 分页查询用户列表 | `page, size, keyword` | `{ total, items: [...] }` |
| 新增用户 | POST | /admin/users | 管理员新增用户 | `{ username, password, email, role_id }` | `{ id }` |
| 编辑用户 | PUT | /admin/users/{id} | 编辑用户信息 | `{ email, description, role_id }` | `null` |
| 删除用户 | DELETE | /admin/users/{id} | 删除用户 | - | `null` |
| 禁用用户 | POST | /admin/users/{id}/disable | 禁用用户 | - | `null` |
| 启用用户 | POST | /admin/users/{id}/enable | 启用用户 | - | `null` |

#### 2.3.2 图书管理

| 接口名称 | 方法 | 路径 | 描述 | 请求参数 | 响应 Data |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 图书列表 | GET | /admin/books | 图书管理列表 | `page, size, keyword, status` | `{ total, items: [...] }` |
| 新增图书 | POST | /admin/books | 管理员新增图书 | `{ title, isbn, publisher_id, category_id, author_ids[], price, ... }` | `{ id }` |
| 编辑图书 | PUT | /admin/books/{id} | 管理员编辑 | `{ ... }` | `null` |
| 删除图书 | DELETE | /admin/books/{id} | 删除图书 | - | `null` |

#### 2.3.3 基础数据管理

**出版社：**

| 接口名称 | 方法 | 路径 | 描述 | 请求参数 | 响应 Data |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 出版社列表 | GET | /admin/publishers | 分页、搜索 | `page, size, keyword` | `{ total, items: [...] }` |
| 新增出版社 | POST | /admin/publishers | 新增 | `{ name }` | `{ id }` |
| 编辑出版社 | PUT | /admin/publishers/{id} | 修改 | `{ name }` | `null` |
| 删除出版社 | DELETE | /admin/publishers/{id} | 删除 | - | `null` |

**作者：**

| 接口名称 | 方法 | 路径 | 描述 | 请求参数 | 响应 Data |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 作者列表 | GET | /admin/authors | 分页、搜索 | `page, size, keyword` | `{ total, items: [...] }` |
| 新增作者 | POST | /admin/authors | 新增 | `{ name, description }` | `{ id }` |
| 编辑作者 | PUT | /admin/authors/{id} | 修改 | `{ name, description }` | `null` |
| 删除作者 | DELETE | /admin/authors/{id} | 删除 | - | `null` |

**分类：**

| 接口名称 | 方法 | 路径 | 描述 | 请求参数 | 响应 Data |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 分类列表 | GET | /admin/categories | 分页、搜索 | `page, size, keyword` | `{ total, items: [...] }` |
| 新增分类 | POST | /admin/categories | 新增 | `{ name, description }` | `{ id }` |
| 编辑分类 | PUT | /admin/categories/{id} | 修改 | `{ name, description }` | `null` |
| 删除分类 | DELETE | /admin/categories/{id} | 删除 | - | `null` |

#### 2.3.4 借阅管理

| 接口名称 | 方法 | 路径 | 描述 | 请求参数 | 响应 Data |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 借阅列表 | GET | /admin/borrows | 所有借阅记录 | `page, size, status, username` | `{ total, items: [...] }` |
| 确认归还 | POST | /admin/borrows/{id}/return | 管理员确认归还 | - | `null` |
| 标记挂失 | POST | /admin/borrows/{id}/loss | 管理员标记挂失 | - | `null` |

#### 2.3.5 公告管理

| 接口名称 | 方法 | 路径 | 描述 | 请求参数 | 响应 Data |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 公告列表 | GET | /admin/notices | 管理员分页查询 | `page, size, keyword` | `{ total, items: [...] }` |
| 新增公告 | POST | /admin/notices | 发布公告 | `{ title, content }` | `{ id }` |
| 编辑公告 | PUT | /admin/notices/{id} | 编辑 | `{ title, content }` | `null` |
| 删除公告 | DELETE | /admin/notices/{id} | 删除 | - | `null` |

#### 2.3.6 系统监控

| 接口名称 | 方法 | 路径 | 描述 | 响应 Data 结构 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 大屏统计 | GET | /admin/dashboard | 获取所有图表数据 | 见下方 JSON |
| 审计日志 | GET | /admin/audit-logs | 分页查询日志 | `page, size, username` | `{ total, items: [...] }` |
| 系统监控 | GET | /admin/system/monitor | 获取服务器状态 | 见下方 JSON |

**大屏统计响应 Data 示例：**

```json
{
    "publisher_stats": [
        { "name": "清华出版社", "count": 120 },
        { "name": "机械工业出版社", "count": 85 }
    ],
    "book_status_pie": [
        { "value": 300, "name": "未借出" },
        { "value": 50, "name": "已借出" },
        { "value": 5, "name": "挂失" }
    ],
    "category_stats": [
        { "name": "计算机", "count": 200 },
        { "name": "文学", "count": 150 }
    ],
    "borrow_top10": [
        { "title": "Python编程", "count": 50 },
        { "title": "三体", "count": 42 }
    ],
    "score_top10": [
        { "title": "算法导论", "score": 9.8 },
        { "title": "百年孤独", "score": 9.6 }
    ]
}
```

**系统监控响应 Data 示例：**

```json
{
    "cpu": {
        "percent": 45.5,
        "count": 4
    },
    "memory": {
        "total": 16384,
        "used": 8192,
        "percent": 50.0
    },
    "disk": [
        { "device": "/dev/sda1", "total": 500, "used": 200, "percent": 40.0 }
    ]
}
```

### 2.4 公开/通用模块

| 接口名称 | 方法 | 路径 | 描述 | 请求参数 | 响应 Data |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 图书列表 | GET | /api/books | 分页查询图书 | `page, size, keyword, category_id...` | `{ total, items: [...] }` |
| 图书详情 | GET | /api/books/{id} | 获取图书详情 | - | `{ ... }` |
| 最新公告 | GET | /api/notices/latest | 获取最新5条公告 | - | `[ ... ]` |

## 3. 关键业务逻辑说明

### 3.1 权限控制

* **认证方式**：所有接口（除 `/auth/*` 和 `/api/notices/latest` 外）均需在 Header 中携带 `Authorization: Bearer <token>`。
* **路径鉴权**：
    * `/auth/*` - 公开接口（登录、注册）
    * `/user/*` - 需要登录，所有登录用户可访问
    * `/admin/*` - 需要登录且 `is_admin=true`
    * `/api/*` - 公开或需要登录（根据业务需求）
* **JWT Claims**：
    ```json
    {
      "sub": "user_id",
      "username": "admin",
      "is_admin": true,
      "exp": 1234567890
    }
    ```
* **权限检查**：
    * 访问 `/admin/*` 时，中间件检查 `is_admin` 字段，若为 false 返回 403 Forbidden
    * 用户登录前检查 `status` 字段，禁用用户（status=0）无法登录

### 3.2 借阅状态流转

| 操作 | 发起方 | borrow_record 状态 | book 状态 | 说明 |
|------|--------|-------------------|-----------|------|
| 发起借阅 | 用户 | 0 (未到期) | 1 (已借出) | 需检查图书状态和用户借阅限制 |
| 申请归还 | 用户 | 不变 | 不变 | 管理员确认后处理 |
| 确认归还 | 管理员 | 2 (已归还) | 0 (未借出) | 记录 return_time |
| 标记挂失 | 管理员 | 标记异常 | 2 (挂失) | 记录挂失信息 |

**状态值说明：**
* `borrow_record.status`: 0-未到期, 1-逾期, 2-已归还
* `book.status`: 0-未借出, 1-已借出, 2-挂失

### 3.3 分页参数

* **统一格式**：
    * `page`: 当前页码，默认 1
    * `size`: 每页条数，默认 10
* **列表响应**：
    ```json
    {
      "code": 200,
      "msg": "success",
      "data": {
        "total": 100,
        "items": [ ... ]
      }
    }
    ```
