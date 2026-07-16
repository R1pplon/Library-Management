# 图书管理系统 API 文档

## 基本信息

- **Base URL**: `http://localhost:5000`
- **认证方式**: JWT Token (Cookie)
- **内容类型**: `application/json`

---

## 通用说明

### 认证方式

Token 通过 **Cookie** 传递，由后端自动管理：

- **登录成功**: 后端会在响应中设置 `access_token` Cookie
- **后续请求**: 浏览器自动携带 Cookie，无需手动处理
- **登出**: 后端清除 Cookie

除公开接口外，所有请求会自动携带认证 Cookie 。

### 请求头

所有请求建议携带：

```
Content-Type: application/json
```

### 响应格式

```json
{
    "code": 200,
    "msg": "操作成功",
    "data": {}
}
```

| Code | 说明 |
|------|------|
| 200 | 成功 |
| 201 | 创建成功 |
| 400 | 参数错误 |
| 401 | 未登录/Token失效 |
| 403 | 无权限 |
| 404 | 资源不存在 |
| 500 | 服务器错误 |

### 分页参数

| 参数 | 类型 | 默认值 | 说明 |
|------|------|--------|------|
| page | int | 1 | 页码 |
| size | int | 10 | 每页条数 (1-100) |

### 分页响应

```json
{
    "total": 100,
    "items": [...]
}
```

---

## 1. 认证模块 (公开接口)

### 1.1 用户登录

```
POST /auth/login
```

**请求体:**

```json
{
    "username": "admin",
    "password": "password123"
}
```

**响应:**
```json
{
    "code": 200,
    "msg": "登录成功",
    "data": {
        "user_info": {
            "user_id": 1,
            "username": "admin",
            "email": "admin@example.com",
            "status": 1,
            "description": "系统管理员",
            "register_time": "2024-01-01T10:00:00",
            "last_login_time": "2024-12-29T10:00:00",
            "roles": [
                {"id": 1, "role_name": "ADMIN", "role_desc": "管理员"}
            ]
        }
    }
}
```

**说明**: Token 会自动存储在 `access_token` Cookie 中，后续请求无需手动携带。

---

### 1.2 用户注册

```
POST /auth/register
```

**请求体:**

```json
{
    "username": "newuser",
    "password": "password123",
    "email": "user@example.com"
}
```

**响应:**
```json
{
    "code": 200,
    "msg": "注册成功",
    "data": {
        "id": 11
    }
}
```

---

### 1.3 用户登出

```
POST /auth/logout
```

**请求头:** `Content-Type: application/json` (Cookie 自动携带)

**响应:**

```json
{
    "code": 200,
    "msg": "登出成功",
    "data": null
}
```

---

### 1.4 获取当前用户

```
GET /auth/me
```

**请求头:** `Content-Type: application/json` (Cookie 自动携带)

**响应:**

```json
{
    "code": 200,
    "msg": "获取成功",
    "data": {
        "id": 1,
        "username": "admin",
        "is_admin": true,
        "email": "admin@example.com",
        "description": "系统管理员",
        "status": 1,
        "register_time": "2024-01-01T10:00:00",
        "last_login_time": "2024-12-29T10:00:00",
        "roles": [
            {"id": 1, "role_name": "ADMIN", "role_desc": "管理员"}
        ]
    }
}
```

---

### 1.5 修改密码

```
PUT /auth/password
```

**请求头:** `Content-Type: application/json` (Cookie 自动携带)

**请求体:**

```json
{
    "old_password": "oldpass123",
    "new_password": "newpass123"
}
```

**响应:**

```json
{
    "code": 200,
    "msg": "密码修改成功",
    "data": null
}
```

---

## 2. 用户模块 (需登录)

### 2.1 获取个人详情

```
GET /user/profile
```

**请求头:** `Content-Type: application/json` (Cookie 自动携带)

**响应:**

```json
{
    "code": 200,
    "msg": "获取成功",
    "data": {
        "id": 1,
        "username": "zhangsan",
        "email": "zhangsan@example.com",
        "description": "图书爱好者",
        "status": 1,
        "register_time": "2024-01-15T10:30:00",
        "last_login_time": "2024-12-28T15:20:00",
        "roles": [
            {"id": 2, "role_name": "USER", "role_desc": "普通用户"}
        ]
    }
}
```

---

### 2.2 修改个人信息

```
PUT /user/profile
```

**请求头:** `Content-Type: application/json` (Cookie 自动携带)

**请求体:**
```json
{
    "email": "newemail@example.com",
    "description": "更新后的描述"
}
```

**响应:**
```json
{
    "code": 200,
    "msg": "更新成功",
    "data": null
}
```

---

### 2.3 我的借阅列表

```
GET /user/borrows?page=1&size=10&status=0
```

**请求头:** `Content-Type: application/json` (Cookie 自动携带)

**查询参数:**

| 参数 | 类型 | 说明 |
|------|------|------|
| page | int | 页码 (默认1) |
| size | int | 每页条数 (默认10) |
| status | int | 状态: 0-未到期, 1-逾期, 2-已归还 (不传查所有) |

**响应:**
```json
{
    "code": 200,
    "msg": "获取成功",
    "data": {
        "total": 15,
        "items": [
            {
                "id": 101,
                "book": {
                    "id": 1,
                    "title": "Python编程从入门到实践",
                    "cover_url": "https://example.com/covers/1.jpg",
                    "isbn": "9787115428028",
                    "authors": [{"id": 1, "name": "Eric Matthes"}],
                    "score": 9.2,
                    "price": 89.00
                },
                "borrow_time": "2024-12-01T10:00:00",
                "due_time": "2024-12-31T10:00:00",
                "return_time": null,
                "status": 0
            }
        ]
    }
}
```

---

### 2.4 发起借阅

```
POST /user/borrows
```

**请求头:** `Content-Type: application/json` (Cookie 自动携带)

**请求体:**
```json
{
    "book_id": 1
}
```

**响应:**
```json
{
    "code": 201,
    "msg": "借阅成功",
    "data": {
        "id": 101
    }
}
```

---

### 2.5 申请归还

```
POST /user/borrows/{id}/return
```

**请求头:** `Content-Type: application/json` (Cookie 自动携带)

**路径参数:**
- `id`: 借阅记录ID

**响应:**

```json
{
    "code": 200,
    "msg": "归还申请已提交",
    "data": null
}
```

---

### 2.6 我的收藏列表

```
GET /user/collects?page=1&size=10&keyword=Python
```

**请求头:** `Content-Type: application/json` (Cookie 自动携带)

**查询参数:**
| 参数 | 类型 | 说明 |
|------|------|------|
| page | int | 页码 (默认1) |
| size | int | 每页条数 (默认10) |
| keyword | string | 搜索关键词 (匹配图书标题或作者) |

**响应:**
```json
{
    "code": 200,
    "msg": "获取成功",
    "data": {
        "total": 8,
        "items": [
            {
                "id": 201,
                "book": {
                    "id": 5,
                    "title": "三体",
                    "cover_url": "https://example.com/covers/5.jpg",
                    "isbn": "9787536692930",
                    "authors": [{"id": 3, "name": "刘慈欣"}],
                    "score": 9.6,
                    "price": 59.00
                },
                "collect_time": "2024-12-10T14:30:00"
            }
        ]
    }
}
```

---

### 2.7 添加收藏

```
POST /user/collects
```

**请求头:** `Content-Type: application/json` (Cookie 自动携带)

**请求体:**
```json
{
    "book_id": 5
}
```

**响应:**
```json
{
    "code": 201,
    "msg": "收藏成功",
    "data": {
        "id": 201
    }
}
```

---

### 2.8 取消收藏

```
DELETE /user/collects/{id}
```

**请求头:** `Content-Type: application/json` (Cookie 自动携带)

**路径参数:**
- `id`: 收藏记录ID

**响应:**
```json
{
    "code": 200,
    "msg": "取消收藏成功",
    "data": null
}
```

---

## 3. 公开API模块

### 3.1 图书列表

```
GET /api/books?page=1&size=10&keyword=Python&category_id=1
```

**查询参数:**
| 参数 | 类型 | 说明 |
|------|------|------|
| page | int | 页码 (默认1) |
| size | int | 每页条数 (默认10) |
| keyword | string | 搜索关键词 |
| category_id | int | 分类ID筛选 |

**响应:**
```json
{
    "code": 200,
    "msg": "获取成功",
    "data": {
        "total": 50,
        "items": [
            {
                "id": 1,
                "title": "Python编程从入门到实践",
                "isbn": "9787115428028",
                "cover_url": "https://example.com/covers/1.jpg",
                "authors": [{"id": 1, "name": "Eric Matthes"}],
                "publisher": {"id": 1, "name": "机械工业出版社"},
                "category": {"id": 1, "name": "计算机"},
                "price": 89.00,
                "score": 9.2,
                "status": 0
            }
        ]
    }
}
```

---

### 3.2 图书详情

```
GET /api/books/{id}
```

**路径参数:**
- `id`: 图书ID

**响应:**
```json
{
    "code": 200,
    "msg": "获取成功",
    "data": {
        "id": 1,
        "title": "Python编程从入门到实践",
        "isbn": "9787115428028",
        "cover_url": "https://example.com/covers/1.jpg",
        "description": "本书是一本针对所有层次的Python读者而作的Python入门书",
        "authors": [
            {"id": 1, "name": "Eric Matthes", "description": "Python资深开发者"}
        ],
        "publisher": {"id": 1, "name": "机械工业出版社"},
        "category": {"id": 1, "name": "计算机", "description": "计算机类图书"},
        "price": 89.00,
        "score": 9.2,
        "status": 0,
        "create_time": "2024-01-01T10:00:00"
    }
}
```

---

### 3.3 最新公告

```
GET /api/notices/latest
```

**响应:**
```json
{
    "code": 200,
    "msg": "获取成功",
    "data": [
        {
            "id": 1,
            "title": "图书馆开放时间调整通知",
            "content": "即日起图书馆开放时间调整为...",
            "publish_time": "2024-12-29T10:00:00"
        }
    ]
}
```

---

### 3.4 公告列表

```
GET /api/notices?page=1&size=10&keyword=通知
```

**查询参数:**
| 参数 | 类型 | 说明 |
|------|------|------|
| page | int | 页码 (默认1) |
| size | int | 每页条数 (默认10) |
| keyword | string | 搜索关键词 |

**响应:**
```json
{
    "code": 200,
    "msg": "获取成功",
    "data": {
        "total": 50,
        "page": 1,
        "size": 10,
        "items": [
            {
                "id": 1,
                "title": "图书馆开放时间调整通知",
                "content": "即日起图书馆开放时间调整为...",
                "create_time": "2024-12-29T10:00:00"
            }
        ]
    }
}
```

---

## 4. 管理员模块 (需管理员权限)

### 4.1 用户管理

#### 4.1.1 用户列表

```
GET /admin/users?page=1&size=10&keyword=zhang
```

**查询参数:**
| 参数 | 类型 | 说明 |
|------|------|------|
| page | int | 页码 |
| size | int | 每页条数 |
| keyword | string | 用户名搜索 |

**响应:**
```json
{
    "code": 200,
    "msg": "获取成功",
    "data": {
        "total": 25,
        "items": [
            {
                "id": 2,
                "username": "zhangsan",
                "email": "zhangsan@example.com",
                "description": "普通用户",
                "status": 1,
                "roles": [{"id": 2, "role_name": "USER"}]
            }
        ]
    }
}
```

---

#### 4.1.2 新增用户

```
POST /admin/users
```

**请求头:** `Content-Type: application/json` (Cookie 自动携带)

**请求体:**
```json
{
    "username": "newuser",
    "password": "password123",
    "email": "user@example.com",
    "role_id": 2
}
```

**响应:**
```json
{
    "code": 201,
    "msg": "创建成功",
    "data": {
        "id": 12
    }
}
```

---

#### 4.1.3 编辑用户

```
PUT /admin/users/{id}
```

**请求头:** `Content-Type: application/json` (Cookie 自动携带)

**请求体:**
```json
{
    "email": "newemail@example.com",
    "description": "更新后的描述",
    "role_id": 2
}
```

**响应:**
```json
{
    "code": 200,
    "msg": "更新成功",
    "data": null
}
```

---

#### 4.1.4 删除用户

```
DELETE /admin/users/{id}
```

**请求头:** `Content-Type: application/json` (Cookie 自动携带)

**响应:**
```json
{
    "code": 200,
    "msg": "删除成功",
    "data": null
}
```

---

#### 4.1.5 禁用/启用用户

```
POST /admin/users/{id}/disable
POST /admin/users/{id}/enable
```

**请求头:** `Content-Type: application/json` (Cookie 自动携带)

**响应:**
```json
{
    "code": 200,
    "msg": "操作成功",
    "data": null
}
```

---

#### 4.1.6 获取角色列表

```
GET /admin/users/roles
```

**请求头:** `Content-Type: application/json` (Cookie 自动携带)

**响应:**
```json
{
    "code": 200,
    "msg": "获取成功",
    "data": [
        {"id": 1, "role_name": "ADMIN", "role_desc": "管理员"},
        {"id": 2, "role_name": "USER", "role_desc": "普通用户"}
    ]
}
```

---

### 4.2 图书管理

#### 4.2.1 图书列表

```
GET /admin/books?page=1&size=10&keyword=Python&status=0
```

**查询参数:**
| 参数 | 类型 | 说明 |
|------|------|------|
| page | int | 页码 |
| size | int | 每页条数 |
| keyword | string | 搜索关键词 |
| status | int | 状态: 0-未借出, 1-已借出, 2-挂失 |

**响应:**
```json
{
    "code": 200,
    "msg": "获取成功",
    "data": {
        "total": 100,
        "items": [
            {
                "id": 1,
                "title": "Python编程从入门到实践",
                "isbn": "9787115428028",
                "cover_url": "https://example.com/covers/1.jpg",
                "authors": [{"id": 1, "name": "Eric Matthes"}],
                "publisher": {"id": 1, "name": "机械工业出版社"},
                "category": {"id": 1, "name": "计算机"},
                "price": 89.00,
                "score": 9.2,
                "status": 0
            }
        ]
    }
}
```

---

#### 4.2.2 新增图书

```
POST /admin/books
```

**请求头:** `Content-Type: application/json` (Cookie 自动携带)

**请求体:**
```json
{
    "title": "算法导论",
    "isbn": "9787111407010",
    "cover_url": "https://example.com/covers/2.jpg",
    "description": "计算机算法经典教材",
    "publisher_id": 1,
    "category_id": 1,
    "author_ids": [2, 3],
    "price": 128.00,
    "score": 9.8
}
```

**响应:**
```json
{
    "code": 201,
    "msg": "创建成功",
    "data": {
        "id": 101
    }
}
```

---

#### 4.2.3 编辑图书

```
PUT /admin/books/{id}
```

**请求头:** `Content-Type: application/json` (Cookie 自动携带)

**请求体:**
```json
{
    "title": "更新后的标题",
    "price": 99.00,
    "author_ids": [2]
}
```

**响应:**
```json
{
    "code": 200,
    "msg": "更新成功",
    "data": null
}
```

---

#### 4.2.4 删除图书

```
DELETE /admin/books/{id}
```

**请求头:** `Content-Type: application/json` (Cookie 自动携带)

**响应:**
```json
{
    "code": 200,
    "msg": "删除成功",
    "data": null
}
```

---

### 4.3 出版社管理

**GET请求为公开接口，POST/PUT/DELETE需管理员权限**

```
GET /publishers?page=1&size=10&keyword=机械
POST /publishers                { "name": "清华大学出版社" }
PUT /publishers/{id}           { "name": "更新后的名称" }
DELETE /publishers/{id}
```

**GET查询参数:**
| 参数 | 类型 | 说明 |
|------|------|------|
| page | int | 页码 (默认1) |
| size | int | 每页条数 (默认10) |
| keyword | string | 名称搜索 |

**POST请求头:** `Content-Type: application/json` (Cookie 自动携带)

**响应 (GET分页):**
```json
{
    "code": 200,
    "msg": "获取成功",
    "data": {
        "total": 10,
        "page": 1,
        "size": 10,
        "items": [
            {"id": 1, "name": "机械工业出版社", "create_time": "2024-01-01T10:00:00"}
        ]
    }
}
```

**响应 (POST创建):**
```json
{
    "code": 201,
    "msg": "创建成功",
    "data": {"id": 11, "name": "清华大学出版社", "create_time": "2024-12-30T10:00:00"}
}
```

---

### 4.4 作者管理

**GET请求为公开接口，POST/PUT/DELETE需管理员权限**

```
GET /authors?page=1&size=10&keyword=刘
POST /authors                   { "name": "刘慈欣", "description": "科幻小说作家" }
PUT /authors/{id}              { "name": "更新后的名称", "description": "..." }
DELETE /authors/{id}
```

**GET查询参数:**
| 参数 | 类型 | 说明 |
|------|------|------|
| page | int | 页码 (默认1) |
| size | int | 每页条数 (默认10) |
| keyword | string | 名称搜索 |

**POST请求头:** `Content-Type: application/json` (Cookie 自动携带)

**响应 (GET分页):**
```json
{
    "code": 200,
    "msg": "获取成功",
    "data": {
        "total": 15,
        "page": 1,
        "size": 10,
        "items": [
            {"id": 1, "name": "刘慈欣", "description": "科幻小说作家"}
        ]
    }
}
```

**响应 (POST创建):**
```json
{
    "code": 201,
    "msg": "创建成功",
    "data": {"id": 21, "name": "刘慈欣", "description": "科幻小说作家"}
}
```

---

### 4.5 分类管理

**GET请求为公开接口，POST/PUT/DELETE需管理员权限**

```
GET /categories?page=1&size=10&keyword=计算机
POST /categories                { "name": "历史", "description": "历史类图书" }
PUT /categories/{id}           { "name": "更新后的名称", "description": "..." }
DELETE /categories/{id}
```

**GET查询参数:**
| 参数 | 类型 | 说明 |
|------|------|------|
| page | int | 页码 (默认1) |
| size | int | 每页条数 (默认10) |
| keyword | string | 名称搜索 |

**POST请求头:** `Content-Type: application/json` (Cookie 自动携带)

**响应 (GET分页):**
```json
{
    "code": 200,
    "msg": "获取成功",
    "data": {
        "total": 8,
        "page": 1,
        "size": 10,
        "items": [
            {"id": 1, "name": "计算机", "description": "计算机类图书"}
        ]
    }
}
```

**响应 (POST创建):**
```json
{
    "code": 201,
    "msg": "创建成功",
    "data": {"id": 31, "name": "历史", "description": "历史类图书"}
}
```

#### 4.2.5 获取图书管理选项

```
GET /admin/books/options
```

**请求头:** `Content-Type: application/json` (Cookie 自动携带)

**响应:**
```json
{
    "code": 200,
    "msg": "获取成功",
    "data": {
        "publishers": [
            {"id": 1, "name": "机械工业出版社"},
            {"id": 2, "name": "清华大学出版社"}
        ],
        "categories": [
            {"id": 1, "name": "计算机"},
            {"id": 2, "name": "文学"}
        ],
        "authors": [
            {"id": 1, "name": "Eric Matthes"},
            {"id": 2, "name": "刘慈欣"}
        ]
    }
}
```

---

### 4.6 借阅管理

#### 4.6.1 借阅列表

```
GET /admin/borrows?page=1&size=10&status=0&username=zhang
```

**查询参数:**
| 参数 | 类型 | 说明 |
|------|------|------|
| page | int | 页码 |
| size | int | 每页条数 |
| status | int | 状态: 0-未到期, 1-逾期, 2-已归还 |
| username | string | 用户名搜索 |

**响应:**
```json
{
    "code": 200,
    "msg": "获取成功",
    "data": {
        "total": 20,
        "items": [
            {
                "id": 101,
                "user": {"id": 2, "username": "zhangsan"},
                "book": {
                    "id": 1,
                    "title": "Python编程从入门到实践",
                    "cover_url": "https://example.com/covers/1.jpg"
                },
                "borrow_time": "2024-12-01T10:00:00",
                "due_time": "2024-12-31T10:00:00",
                "return_time": null,
                "status": 0
            }
        ]
    }
}
```

---

#### 4.6.2 确认归还

```
POST /admin/borrows/{id}/return
```

**请求头:** `Content-Type: application/json` (Cookie 自动携带)

**响应:**
```json
{
    "code": 200,
    "msg": "归还成功",
    "data": null
}
```

---

#### 4.6.3 标记挂失

```
POST /admin/borrows/{id}/loss
```

**请求头:** `Content-Type: application/json` (Cookie 自动携带)

**响应:**
```json
{
    "code": 200,
    "msg": "已标记挂失",
    "data": null
}
```

---

### 4.7 公告管理

```
GET /admin/notices?page=1&size=10&keyword=通知
POST /admin/notices              { "title": "新公告", "content": "公告内容..." }
PUT /admin/notices/{id}          { "title": "更新标题", "content": "更新内容..." }
DELETE /admin/notices/{id}
```

---

### 4.8 仪表盘统计

```
GET /admin/dashboard
```

**请求头:** `Content-Type: application/json` (Cookie 自动携带)

**响应:**
```json
{
    "code": 200,
    "msg": "获取成功",
    "data": {
        "publisher_stats": [
            {"name": "清华出版社", "count": 120},
            {"name": "机械工业出版社", "count": 85}
        ],
        "book_status_pie": [
            {"value": 300, "name": "未借出"},
            {"value": 50, "name": "已借出"},
            {"value": 5, "name": "挂失"}
        ],
        "category_stats": [
            {"name": "计算机", "count": 200},
            {"name": "文学", "count": 150}
        ],
        "borrow_top10": [
            {"title": "Python编程", "count": 50},
            {"title": "三体", "count": 42}
        ],
        "score_top10": [
            {"title": "算法导论", "score": 9.8},
            {"title": "百年孤独", "score": 9.6}
        ]
    }
}
```

---

### 4.9 审计日志

```
GET /admin/audit-logs?page=1&size=10&username=admin
```

**查询参数:**
| 参数 | 类型 | 说明 |
|------|------|------|
| page | int | 页码 |
| size | int | 每页条数 |
| username | string | 用户名搜索 |

**响应:**
```json
{
    "code": 200,
    "msg": "获取成功",
    "data": {
        "total": 100,
        "items": [
            {
                "id": 1,
                "user": {"id": 1, "username": "admin"},
                "action": "LOGIN",
                "description": "用户登录",
                "ip_address": "192.168.1.100",
                "create_time": "2024-12-29T10:00:00"
            }
        ]
    }
}
```

---

### 4.10 系统监控

```
GET /admin/system/monitor
```

**请求头:** `Content-Type: application/json` (Cookie 自动携带)

**响应:**
```json
{
    "code": 200,
    "msg": "获取成功",
    "data": {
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
            {
                "device": "C:",
                "total": 500,
                "used": 200,
                "percent": 40.0
            }
        ]
    }
}
```

---

## 状态码说明

### 借阅记录状态 (borrow_record.status)
| 值 | 说明 |
|----|------|
| 0 | 未到期 |
| 1 | 逾期 |
| 2 | 已归还 |

### 图书状态 (book.status)
| 值 | 说明 |
|----|------|
| 0 | 未借出 |
| 1 | 已借出 |
| 2 | 挂失 |

### 用户状态 (user.status)
| 值 | 说明 |
|----|------|
| 0 | 禁用 |
| 1 | 正常 |

---

## 测试账号

| 用户名 | 密码 | 角色 |
|--------|------|------|
| admin | admin123 | 管理员 |
| user | user123 | 普通用户 |

---

## 错误示例

### 400 参数错误
```json
{
    "code": 400,
    "msg": "缺少必填字段: username",
    "data": null
}
```

### 401 未登录
```json
{
    "code": 401,
    "msg": "未登录或Token已过期",
    "data": null
}
```

### 403 无权限
```json
{
    "code": 403,
    "msg": "无权限访问",
    "data": null
}
```

### 404 资源不存在
```json
{
    "code": 404,
    "msg": "资源不存在",
    "data": null
}
```

### 500 服务器错误
```json
{
    "code": 500,
    "msg": "服务器内部错误",
    "data": null
}
```
