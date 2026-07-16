# Book Management System

## 技术栈

数据库: mysql
后端: python flask
前端: vue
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

## 整体架构设计

### 项目结构（分层架构）

```txt
library_management/back_end/
├── app/                    # 应用主目录
│   ├── controllers/       # 控制器层（HTTP请求处理）
│   ├── services/         # 业务逻辑层
│   ├── repository/       # 数据访问层
│   ├── models/           # 数据模型层
│   ├── dto/             # 数据传输对象
│   ├── decorators/       # 装饰器（权限验证等）
│   ├── utils/           # 工具类
│   └── config.py        # 配置文件
├── docs/                # 项目文档
├── run.py              # 应用启动文件
└── API.openapi.yaml    # OpenAPI规范
```

1. **数据层**
    * `models/`: 数据库表结构定义。
    * `repository/`: 数据库 CRUD (增删改查) 操作封装。
2. **业务逻辑层**
    * `service/`: 处理核心业务逻辑（如借书时的库存检查、逾期计算）。
    * `dto/`: 数据格式转换与验证。
3. **表现/控制层**
    * `controllers/`: 接收 HTTP 请求，调用 Service，返回 HTTP 响应。
    * `decorators/`: 权限验证与身份认证。
4. **基础设施**
    * `config.py`: 配置管理。
    * `utils/`: 通用工具类。

| 目录/文件 | 职责说明 | 关键文件示例 |
| :--- | :--- | :--- |
| **`app/`** | 应用核心目录，包含所有业务代码 | - |
| **`controllers/`** | **控制层**：负责路由分发，处理请求参数，返回 JSON | `auth_controller.py`<br>`admin_book_controller.py` |
| **`service/`** | **服务层**：核心业务逻辑，调用 Repository 处理数据 | `auth_service.py`<br>`admin_book_service.py` |
| **`repository/`** | **仓储层**：直接与数据库交互，执行 SQL 操作 | `user_repository.py`<br>`borrow_record_repository.py` |
| **`models/`** | **模型层**：数据库表对应的 ORM 类定义 | `user.py`, `book.py`, `borrow_record.py` |
| **`dto/`** | **数据传输对象**：定义 API 接口的输入输出格式 | `user_dto.py`, `response_dto.py` |
| **`decorators/`** | **装饰器**：实现 AOP（如登录拦截、权限校验） | `auth.py` (包含 `@login_required` 等) |
| **`utils/`** | **工具类**：通用的辅助函数 | `response.py` (统一响应格式封装) |
| **`docs/`** | **文档**：详细的业务逻辑说明与数据库设计文档 | `*.md` 文件 |

### 核心模块

```txt
├── 用户模块 (User)
│   ├── controllers/user_controller.py
│   ├── services/user_service.py
│   ├── repository/user_repository.py
│   └── models/user.py
│
├── 认证模块 (Auth)
│   ├── controllers/auth_controller.py
│   ├── services/auth_service.py
│   └── decorators/auth.py
│
├── 图书模块 (Book)
│   ├── controllers/admin_book_controller.py
│   ├── controllers/api_book_controller.py
│   ├── services/admin_book_service.py
│   ├── services/api_book_service.py
│   ├── repository/admin_book_repository.py
│   └── models/book.py
│
├── 借阅模块 (Borrow)
│   ├── controllers/admin_borrow_controller.py
│   ├── services/admin_borrow_service.py
│   ├── repository/admin_borrow_repository.py
│   └── models/borrow_record.py
│
├── 公告模块 (Notice)
│   ├── controllers/admin_notice_controller.py
│   ├── controllers/api_notice_controller.py
│   └── services/admin_notice_service.py
│
└── 管理后台 (Admin Dashboard)
    ├── controllers/admin_dashboard_controller.py
    └── services/admin_dashboard_service.py
```

---

## 2. 接口设计

### 通用响应结构

```json
{
    "code": 200,
    "msg": "操作成功",
    "data": {}
}
```

* `code`: 200 表示成功，其他（如 400, 401, 500）表示各种错误。
* `msg`: 提示信息。
* `data`: 返回的具体数据，可以是对象、数组或 null。

### 2.1 认证模块

| 接口名称 | 方法 | 路径 | 描述 | 请求参数 | 响应 Data |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 用户登录 | POST | /api/auth/login | 用户登录获取 Token | `{ username, password }` | `{ token, user_info }` |
| 用户登出 | POST | /api/auth/logout | 用户登出（黑名单Token） | Header: Authorization | `null` |
| 获取当前用户| GET | /api/auth/me | 根据Token获取当前登录用户信息 | Header: Authorization | `{ id, username, role, ... }` |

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
            "role_name": "管理员"
        }
    }
}
```

### 2.2 用户管理模块

| 接口名称 | 方法 | 路径 | 描述 | 请求参数 | 响应 Data |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 用户列表 | GET | /api/users | 分页查询用户列表 | `page, size, keyword` | `{ total, items: [...] }` |
| 新增用户 | POST | /api/users | 管理员新增用户 | `{ username, password, email, role_id }` | `{ id }` |
| 编辑用户 | PUT | /api/users/{id} | 编辑用户信息 | `{ email, description, ... }` | `null` |
| 删除用户 | DELETE | /api/users/{id} | 删除单个用户 | - | `null` |
| 批量删除 | DELETE | /api/users/batch | 批量删除选中行 | `{ ids: [1, 2, 3] }` | `null` |
| 禁用/启用 | PUT | /api/users/{id}/status | 切换用户状态 | `{ status: 0/1 }` | `null` |
| 个人信息 | GET | /api/user/profile | 获取当前用户详细信息 | - | `{ ... }` |
| 修改个人信息| PUT | /api/user/profile | 修改个人信息 | `{ email, description }` | `null` |

### 2.3 基础数据模块 (出版社、作者、分类)

以 **出版社** 为例，作者和分类结构类似。

| 接口名称 | 方法 | 路径 | 描述 | 请求参数 | 响应 Data |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 出版社列表 | GET | /api/publishers | 分页、搜索 | `page, size, keyword` | `{ total, items: [...] }` |
| 新增出版社 | POST | /api/publishers | 新增 | `{ name }` | `{ id }` |
| 编辑出版社 | PUT | /api/publishers/{id} | 修改 | `{ name }` | `null` |
| 删除出版社 | DELETE | /api/publishers/{id} | 删除 | - | `null` |
| 批量删除 | DELETE | /api/publishers/batch | 批量删除 | `{ ids: [...] }` | `null` |

### 2.4 图书管理模块

| 接口名称 | 方法 | 路径 | 描述 | 请求参数 | 响应 Data |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 图书列表 | GET | /api/books | 分页、搜索 | `page, size, keyword, status...` | `{ total, items: [...] }` |
| 图书详情 | GET | /api/books/{id} | 获取图书详情 | - | `{ ... }` |
| 新增图书 | POST | /api/books | 管理员新增图书 | `{ title, isbn, publisher_id, ... }` | `{ id }` |
| 编辑图书 | PUT | /api/books/{id} | 管理员编辑 | `{ ... }` | `null` |
| 删除图书 | DELETE | /api/books/{id} | 删除 | - | `null` |
| 批量删除 | DELETE | /api/books/batch | 批量删除 | `{ ids: [...] }` | `null` |

### 2.5 借阅管理模块

| 接口名称 | 方法 | 路径 | 描述 | 请求参数 | 响应 Data |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 借阅列表 | GET | /api/borrows | 查询借阅记录 | `page, size, status` | `{ total, items: [...] }` |
| 发起借阅 | POST | /api/borrows | 用户借阅图书 | `{ book_id }` | `{ id }` |
| 归还图书 | POST | /api/borrows/{id}/return | 管理员执行归还 | - | `null` |
| 图书挂失 | POST | /api/borrows/{id}/loss | 管理员执行挂失 | - | `null` |

### 2.6 收藏模块

| 接口名称 | 方法 | 路径 | 描述 | 请求参数 | 响应 Data |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 收藏列表 | GET | /api/collects | 获取当前用户收藏 | `page, size, keyword` | `{ total, items: [...] }` |
| 添加收藏 | POST | /api/collects | 添加收藏 | `{ book_id }` | `{ id }` |
| 取消收藏 | DELETE | /api/collects/{id} | 取消单个收藏 | - | `null` |
| 批量取消 | DELETE | /api/collects/batch | 批量取消 | `{ ids: [...] }` | `null` |

### 2.7 公告模块

| 接口名称 | 方法 | 路径 | 描述 | 请求参数 | 响应 Data |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 首页公告 | GET | /api/notices/latest | 获取最新5条公告 | - | `[ ... ]` |
| 公告列表 | GET | /api/notices | 管理员分页查询 | `page, size, keyword` | `{ total, items: [...] }` |
| 新增公告 | POST | /api/notices | 管理员发布公告 | `{ title, content }` | `{ id }` |
| 编辑公告 | PUT | /api/notices/{id} | 编辑 | `{ title, content }` | `null` |
| 删除公告 | DELETE | /api/notices/{id} | 删除 | - | `null` |
| 批量删除 | DELETE | /api/notices/batch | 批量删除 | `{ ids: [...] }` | `null` |

### 2.8 数据大屏模块

此接口一次性返回所有图表所需的数据，减少前端请求次数。

| 接口名称 | 方法 | 路径 | 描述 | 响应 Data 结构 |
| :--- | :--- | :--- | :--- | :--- |
| 大屏统计 | GET | /api/dashboard/stats | 获取所有图表数据 | 见下方 JSON |
**响应 Data 示例：**

```json
{
    "code": 200,
    "msg": "success",
    "data": {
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
}
```

### 2.9 审计与监控模块

| 接口名称 | 方法 | 路径 | 描述 | 请求参数 | 响应 Data |
| :--- | :--- | :--- | :--- | :--- | :--- |
| 审计日志 | GET | /api/audit/logs | 分页查询日志 | `page, size, username` | `{ total, items: [...] }` |
| 系统监控 | GET | /api/monitor/system | 获取服务器状态 | - | 见下方 JSON |
**系统监控响应 Data 示例：**

```json
{
    "code": 200,
    "msg": "success",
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
            { "device": "/dev/sda1", "total": 500, "used": 200, "percent": 40.0 }
        ]
    }
}
```

## 3. 关键业务逻辑说明

1. **权限控制**：
    * 所有接口（除登录外）均需在 Cookie 中携带 JWT token。
    * 后端中间件解析 JWT，若 `role` 为 `user`，访问 `/admin/*` 或删除类接口时应返回 403 Forbidden。
2. **借阅状态流转**：
    * 用户借阅 -> 创建 `borrow_record`，状态为 `0` (未到期)，同时更新 `book` 表状态为 `1` (已借出)。
    * 归还 -> 更新 `borrow_record` 状态为 `2` (已归还)，记录 `return_time`，同时更新 `book` 表状态为 `0` (未借出)。
    * 挂失 -> 更新 `borrow_record` (标记异常)，更新 `book` 表状态为 `2` (挂失)。
3. **分页参数**：
    * 统一使用 `page` (当前页，默认1) 和 `size` (每页条数，默认10)。
    * 列表响应 Data 中必须包含 `total` (总记录数) 以便前端渲染分页器。

## 4. 数据库设计

### 用户表 user

| 字段名             | 类型           | 约束                 | 说明              |
| --------------- | ------------ | ------------------ | --------------- |
| id              | BIGINT       | PK, AUTO_INCREMENT | 用户唯一标识          |
| username        | VARCHAR(50)  | NOT NULL, UNIQUE   | 用户名             |
| password        | VARCHAR(255) | NOT NULL           | 用户密码            |
| email           | VARCHAR(100) |                    | 用户邮箱            |
| status          | TINYINT      | DEFAULT 1          | 用户状态（1 正常，0 禁用） |
| description     | VARCHAR(255) |                    | 用户描述            |
| register_time   | DATETIME     |                    | 注册时间            |
| last_login_time | DATETIME     |                    | 最后登录时间          |

```sql
CREATE TABLE user (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  username VARCHAR(50) NOT NULL UNIQUE,
  password VARCHAR(255) NOT NULL,
  email VARCHAR(100),
  status TINYINT DEFAULT 1 COMMENT '1正常 0禁用',
  description VARCHAR(255),
  register_time DATETIME,
  last_login_time DATETIME
);
```

### 角色表 role

| 字段名       | 类型           | 约束                 | 说明     |
| --------- | ------------ | ------------------ | ------ |
| id        | BIGINT       | PK, AUTO_INCREMENT | 角色唯一标识 |
| role_name | VARCHAR(50)  | NOT NULL, UNIQUE   | 角色名称   |
| role_desc | VARCHAR(100) |                    | 角色描述   |

```sql
CREATE TABLE role (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  role_name VARCHAR(50) NOT NULL UNIQUE,
  role_desc VARCHAR(100)
);
```

### 用户角色表 user_role

| 字段名     | 类型     | 约束 | 说明   |
| ------- | ------ | -- | ---- |
| user_id | BIGINT | PK | 用户ID |
| role_id | BIGINT | PK | 角色ID |

📌 **说明**：用于实现用户与角色的多对多关系。

```sql
CREATE TABLE user_role (
  user_id BIGINT,
  role_id BIGINT,
  PRIMARY KEY (user_id, role_id)
);
```

出版社表 publisher

| 字段名         | 类型           | 约束                 | 说明    |
| ----------- | ------------ | ------------------ | ----- |
| id          | BIGINT       | PK, AUTO_INCREMENT | 出版社ID |
| name        | VARCHAR(100) | NOT NULL, UNIQUE   | 出版社名称 |
| create_time | DATETIME     |                    | 创建时间  |

```sql
CREATE TABLE publisher (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  name VARCHAR(100) NOT NULL UNIQUE,
  create_time DATETIME
);
```

### 作者表 author

| 字段名         | 类型           | 约束                 | 说明   |
| ----------- | ------------ | ------------------ | ---- |
| id          | BIGINT       | PK, AUTO_INCREMENT | 作者ID |
| name        | VARCHAR(100) | NOT NULL           | 作者姓名 |
| description | VARCHAR(255) |                    | 作者简介 |

```sql
CREATE TABLE author (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  name VARCHAR(100) NOT NULL,
  description VARCHAR(255)
);
```

### 分类表 category

| 字段名         | 类型           | 约束                 | 说明   |
| ----------- | ------------ | ------------------ | ---- |
| id          | BIGINT       | PK, AUTO_INCREMENT | 分类ID |
| name        | VARCHAR(100) | NOT NULL, UNIQUE   | 分类名称 |
| description | VARCHAR(255) |                    | 分类描述 |

```sql
CREATE TABLE category (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  name VARCHAR(100) NOT NULL UNIQUE,
  description VARCHAR(255)
);
```

### 图书表 book

| 字段名          | 类型            | 约束                 | 说明                |
| ------------ | ------------- | ------------------ | ----------------- |
| id           | BIGINT        | PK, AUTO_INCREMENT | 图书ID              |
| title        | VARCHAR(200)  | NOT NULL           | 图书标题              |
| cover_url    | VARCHAR(255)  |                    | 封面图片URL           |
| isbn         | VARCHAR(50)   | UNIQUE             | ISBN编号            |
| publisher_id | BIGINT        |                    | 出版社ID             |
| category_id  | BIGINT        |                    | 分类ID              |
| price        | DECIMAL(10,2) |                    | 图书价格              |
| score        | DECIMAL(3,1)  |                    | 评分                |
| status       | TINYINT       |                    | 状态（0未借出，1已借出，2挂失） |
| create_time  | DATETIME      |                    | 入库时间              |

```sql
CREATE TABLE book (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  title VARCHAR(200) NOT NULL,
  cover_url VARCHAR(255),
  isbn VARCHAR(50) UNIQUE,
  publisher_id BIGINT,
  category_id BIGINT,
  price DECIMAL(10,2),
  score DECIMAL(3,1),
  status TINYINT COMMENT '0未借出 1已借出 2挂失',
  create_time DATETIME
);
```

### 图书-作者关联表 book_author

| 字段名       | 类型     | 约束 | 说明   |
| --------- | ------ | -- | ---- |
| book_id   | BIGINT | PK | 图书ID |
| author_id | BIGINT | PK | 作者ID |

📌 **说明**：用于实现图书与作者的多对多关系。

```sql
CREATE TABLE book_author (
  book_id BIGINT,
  author_id BIGINT,
  PRIMARY KEY (book_id, author_id)
);
```

### 借阅记录表 borrow_record

| 字段名 | 类型       | 约束                 | 说明                |
| ----------- | -------- | ------------------ | ----------------- |
| id          | BIGINT   | PK, AUTO_INCREMENT | 借阅记录ID            |
| user_id     | BIGINT   |                    | 用户ID              |
| book_id     | BIGINT   |                    | 图书ID              |
| borrow_time | DATETIME |                    | 借阅时间              |
| due_time    | DATETIME |                    | 应归还时间             |
| return_time | DATETIME |                    | 实际归还时间            |
| status      | TINYINT  |                    | 状态（0未到期，1逾期，2已归还） |

```sql
CREATE TABLE borrow_record (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  user_id BIGINT,
  book_id BIGINT,
  borrow_time DATETIME,
  due_time DATETIME,
  return_time DATETIME,
  status TINYINT COMMENT '0未到期 1逾期 2已归还'
);
```

### 收藏表 book_collect

| 字段名          | 类型       | 约束                 | 说明   |
| ------------ | -------- | ------------------ | ---- |
| id           | BIGINT   | PK, AUTO_INCREMENT | 收藏ID |
| user_id      | BIGINT   |                    | 用户ID |
| book_id      | BIGINT   |                    | 图书ID |
| collect_time | DATETIME |                    | 收藏时间 |

```sql
CREATE TABLE book_collect (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  user_id BIGINT,
  book_id BIGINT,
  collect_time DATETIME
);
```

### 公告表 notice

| 字段名         | 类型           | 约束                 | 说明   |
| ----------- | ------------ | ------------------ | ---- |
| id          | BIGINT       | PK, AUTO_INCREMENT | 公告ID |
| title       | VARCHAR(200) |                    | 公告标题 |
| content     | TEXT         |                    | 公告内容 |
| create_time | DATETIME     |                    | 发布时间 |

```sql
CREATE TABLE notice (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  title VARCHAR(200),
  content TEXT,
  create_time DATETIME
);
```

### 审计日志表 audit_log

| 字段名            | 类型          | 约束                 | 说明    |
| -------------- | ----------- | ------------------ | ----- |
| id             | BIGINT      | PK, AUTO_INCREMENT | 日志ID  |
| username       | VARCHAR(50) |                    | 操作用户名 |
| operation_type | VARCHAR(50) |                    | 操作类型  |
| operation_time | DATETIME    |                    | 操作时间  |
| operator       | VARCHAR(50) |                    | 操作人   |
| event_info     | TEXT        |                    | 操作详情  |

```sql
CREATE TABLE audit_log (
  id BIGINT PRIMARY KEY AUTO_INCREMENT,
  username VARCHAR(50),
  operation_type VARCHAR(50),
  operation_time DATETIME,
  operator VARCHAR(50),
  event_info TEXT
);
```

