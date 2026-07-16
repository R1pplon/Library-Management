# 公开API模块业务实现逻辑

## 目录结构

```
app/
├── controllers/
│   ├── api_book_controller.py    # 图书公开查询控制器
│   └── api_notice_controller.py   # 公告公开查询控制器
├── service/
│   └── api_book_service.py       # 图书公开查询业务逻辑
└── repository/
    └── admin_book_repository.py    # 图书数据访问（复用）
```

## 1. 图书公开查询模块 (api_book)

### 1.1 Controller 层 (api_book_controller.py)

#### 1.1.1 路由映射

| 路由 | 方法 | 装饰器 | 服务函数 | 说明 |
|------|------|---------|----------|------|
| /api/books | GET | 无 | api_get_books_service | 分页查询图书列表 |
| /api/books/{id} | GET | 无 | api_get_book_detail_service | 获取图书详情 |

#### 1.1.2 接口说明

**GET /api/books**

**查询参数：**
- `page`: 页码，默认 1
- `size`: 每页条数，默认 10
- `keyword`: 搜索关键词（匹配图书标题或 ISBN）
- `category_id`: 分类 ID 筛选（可选）

**响应 Data：**
```json
{
    "total": 100,
    "items": [
        {
            "id": 1,
            "title": "Python编程从入门到实践",
            "isbn": "9787115428028",
            "cover_url": "https://example.com/covers/1.jpg",
            "price": 89.00,
            "score": 9.2,
            "status": 0,
            "publisher": {
                "id": 1,
                "name": "人民邮电出版社"
            },
            "category": {
                "id": 1,
                "name": "计算机"
            },
            "authors": [
                {"id": 1, "name": "Eric Matthes"}
            ],
            "create_time": "2024-01-01T00:00:00"
        }
    ]
}
```

**说明：**
- 公开接口，无需登录
- 支持关键词搜索（标题、ISBN）
- 支持按分类筛选
- 返回完整的图书信息（出版社、分类、作者）

**GET /api/books/{id}**

**响应 Data：**
```json
{
    "id": 1,
    "title": "Python编程从入门到实践",
    "isbn": "9787115428028",
    "cover_url": "https://example.com/covers/1.jpg",
    "price": 89.00,
    "score": 9.2,
    "status": 0,
    "publisher": {
        "id": 1,
        "name": "人民邮电出版社"
    },
    "category": {
        "id": 1,
        "name": "计算机"
    },
    "authors": [
        {"id": 1, "name": "Eric Matthes", "description": "Python编程专家"}
    ],
    "create_time": "2024-01-01T00:00:00"
}
```

**说明：**
- 返回单本图书的完整信息
- 包含作者描述信息
- 图书状态：0-未借出，1-已借出，2-挂失

### 1.2 Service 层 (api_book_service.py)

#### 1.2.1 api_get_books_service(page, size, keyword, category_id)

**功能：** 公开接口分页查询图书列表

**流程：**
```
1. 调用 api_get_books_paginated() 获取数据
   └── 支持分类筛选（category_id）
2. 遍历图书，构建响应数据
3. 序列化为 JSON 格式
4. 返回分页结果
```

**代码：**
```python
def api_get_books_service(page, size, keyword, category_id):
    books, total = api_get_books_paginated(page, size, keyword, category_id)

    items = []
    for book in books:
        items.append({
            "id": book.id,
            "title": book.title,
            "isbn": book.isbn,
            "cover_url": book.cover_url,
            "price": float(book.price) if book.price else None,
            "score": float(book.score) if book.score else None,
            "status": book.status,
            "publisher": {...},
            "category": {...},
            "authors": [...],
            "create_time": book.create_time.isoformat()
        })

    return {"total": total, "items": items}, None
```

#### 1.2.2 api_get_book_detail_service(book_id)

**功能：** 获取图书详情

**流程：**
```
1. 根据 book_id 查询图书
   └── 不存在 → 返回 "图书不存在"
2. 构建完整响应数据
3. 包含作者描述信息
4. 返回图书详情
```

**代码：**
```python
def api_get_book_detail_service(book_id):
    book = get_book_detail_by_id(book_id)
    if not book:
        return None, "图书不存在"

    return {
        "id": book.id,
        "title": book.title,
        "isbn": book.isbn,
        "authors": [
            {"id": author.id, "name": author.name, "description": author.description}
            for author in book.authors
        ],
        ...
    }, None
```

### 1.3 Repository 层 (admin_book_repository.py)

#### 1.3.1 api_get_books_paginated(page, size, keyword, category_id)

**功能：** 分页查询图书，支持分类筛选

**流程：**
```
1. 构建基础查询（按 id 倒序）
2. 如果有 keyword，添加标题或 ISBN 模糊匹配
3. 执行分页查询
4. 如果指定了 category_id，在内存中过滤结果
5. 返回结果和总数
```

**注意：**
- 分类筛选在内存中完成（简化实现）
- 关键词匹配使用 OR 条件（标题或 ISBN）

---

## 2. 公告公开查询模块 (api_notice)

### 2.1 Controller 层 (api_notice_controller.py)

#### 2.1.1 路由映射

| 路由 | 方法 | 装饰器 | 服务函数 | 说明 |
|------|------|---------|----------|------|
| /api/notices/latest | GET | 无 | get_latest_notices | 获取最新5条公告 |

#### 2.1.2 接口说明

**GET /api/notices/latest**

**响应 Data：**
```json
[
    {
        "id": 1,
        "title": "图书馆系统维护通知",
        "content": "系统将于本周六凌晨2点进行维护...",
        "create_time": "2024-12-28T10:00:00"
    },
    {
        "id": 2,
        "title": "新书到馆通知",
        "content": "本周新增图书50本...",
        "create_time": "2024-12-25T15:00:00"
    },
    ...
]
```

**说明：**
- 公开接口，无需登录
- 返回最新的 5 条公告
- 按创建时间倒序排列
- 直接返回数组，不包装在对象中

### 2.2 Repository 层 (admin_notice_repository.py)

#### 2.2.1 get_latest_notices(limit=5)

**功能：** 获取最新的 N 条公告

**流程：**
```
1. 按创建时间倒序查询
2. 限制返回数量（默认 5 条）
3. 返回公告列表
```

**代码：**
```python
def get_latest_notices(limit: int = 5):
    return Notice.query.order_by(Notice.create_time.desc()).limit(limit).all()
```

---

## 3. 公开接口特点

### 3.1 权限控制

- **无需登录**：所有公开接口都可以直接访问
- **无需 Token 验证**：不使用 @auth_required 装饰器
- **适用场景**：首页展示、图书浏览、公告查看

### 3.2 响应格式

- **图书列表**：使用分页格式 `{ total, items }`
- **图书详情**：返回单本图书的完整信息
- **公告列表**：直接返回数组，不使用分页

### 3.3 数据安全性

- **隐藏敏感信息**：
  - 不返回用户借阅状态
  - 不返回管理员备注信息
  - 不返回内部 ID
- **公开数据**：
  - 图书基本信息（标题、ISBN、封面、评分）
  - 出版社、分类、作者信息
  - 公告标题和内容

### 3.4 性能考虑

- **分类筛选**：当前实现在内存中过滤，小数据量下性能可接受
- **缓存策略**：可考虑缓存热门图书列表（Redis）
- **数据库查询**：使用索引优化查询速度

---

## 4. 与管理员接口的区别

| 特性 | 公开接口 | 管理员接口 |
|------|---------|-----------|
| 权限控制 | 无需登录 | 需要管理员权限 |
| 数据完整性 | 部分字段 | 完整字段 |
| 操作类型 | 只读查询 | 增删改查 |
| 响应格式 | 简化 | 标准 |
| 业务验证 | 最小化 | 严格验证 |

### 4.1 字段对比示例

**图书对象：**

```python
# 管理员接口返回
{
    "id": 1,
    "title": "...",
    "isbn": "...",
    "cover_url": "...",
    "price": 89.00,
    "score": 9.2,
    "status": 0,
    "create_time": "2024-01-01T00:00:00",
    # 管理员额外信息
    "internal_code": "B001",
    "admin_remark": "热门图书"
}

# 公开接口返回
{
    "id": 1,
    "title": "...",
    "isbn": "...",
    "cover_url": "...",
    "price": 89.00,
    "score": 9.2,
    "status": 0,
    "create_time": "2024-01-01T00:00:00"
}
```

---

## 5. 完整调用链路

### 5.1 图书列表查询流程

```
Client (游客/未登录用户)
    │ GET /api/books?page=1&size=10&keyword=Python&category_id=1
    ▼
api_book_controller.get_books()
    │ 1. 参数验证
    │ 2. 调用服务层
    ▼
api_book_service.api_get_books_service()
    │ 1. 调用仓储层
    ▼
admin_book_repository.api_get_books_paginated()
    │ 1. 构建查询
    │ 2. 支持分类筛选
    │ 3. 分页查询
    │ 4. 内存过滤（如果需要）
    ▼
返回图书列表
    ▼
api_book_service 构建响应数据
    ▼
Controller 返回 JSON 响应
    ▼
Client 渲染图书列表
```

### 5.2 图书详情查询流程

```
Client (游客/未登录用户)
    │ GET /api/books/1
    ▼
api_book_controller.get_book_detail()
    │ 调用服务层
    ▼
api_book_service.api_get_book_detail_service(book_id=1)
    │ 调用仓储层
    ▼
admin_book_repository.get_book_detail_by_id(1)
    │ SELECT * FROM book WHERE id = 1
    │ 关联查询出版社、分类、作者
    ▼
返回图书对象
    ▼
api_book_service 构建响应数据
    ▼
Controller 返回 JSON 响应
    ▼
Client 渲染图书详情页
```

### 5.3 最新公告查询流程

```
Client (首页)
    │ GET /api/notices/latest
    ▼
api_notice_controller.get_latest_notices()
    │ 调用仓储层
    ▼
admin_notice_repository.get_latest_notices(limit=5)
    │ SELECT * FROM notice
    │ ORDER BY create_time DESC
    │ LIMIT 5
    ▼
返回公告数组
    ▼
Controller 返回 JSON 响应
    ▼
Client 渲染公告轮播或列表
```

---

## 6. 扩展点

### 6.1 待实现功能

**图书模块：**
- **热门推荐**：返回热门图书排行
- **新书上架**：返回最新上架的图书
- **相似推荐**：根据当前图书推荐相似书籍
- **图书搜索高亮**：搜索结果中高亮匹配关键词

**公告模块：**
- **公告详情**：/api/notices/{id} 接口
- **分页公告**：/api/notices 支持分页查询
- **公告分类**：按分类筛选公告

### 6.2 性能优化

- **Redis 缓存**：
  - 缓存热门图书列表（TTL: 5分钟）
  - 缓存最新公告（TTL: 2分钟）
  - 缓存基础数据（出版社、分类、作者）

- **数据库优化**：
  - 为搜索字段添加全文索引
  - 为分类筛选添加索引
  - 使用游标分页替代 offset

- **CDN 加速**：
  - 图书封面使用 CDN 加速
  - 静态资源分离

### 6.3 用户体验

- **预加载**：首屏数据提前加载
- **骨架屏**：数据加载时显示骨架屏
- **错误处理**：友好的错误提示
- **加载状态**：显示加载动画

---

## 7. 前端集成示例

### 7.1 图书列表页面

```javascript
// 获取图书列表
async function fetchBooks(page = 1, keyword = '', category = null) {
    const params = new URLSearchParams({
        page: page.toString(),
        size: '10'
    });

    if (keyword) params.append('keyword', keyword);
    if (category) params.append('category_id', category.toString());

    const response = await fetch(`/api/books?${params}`);
    const data = await response.json();

    if (data.code === 200) {
        renderBooks(data.data.items);
        updatePagination(data.data.total);
    }
}
```

### 7.2 图书详情页面

```javascript
// 获取图书详情
async function fetchBookDetail(bookId) {
    const response = await fetch(`/api/books/${bookId}`);
    const data = await response.json();

    if (data.code === 200) {
        renderBookDetail(data.data);
    }
}

// 渲染作者列表
function renderAuthors(authors) {
    authors.forEach(author => {
        console.log(`${author.name}: ${author.description}`);
    });
}
```

### 7.3 公告轮播

```javascript
// 获取最新公告
async function fetchLatestNotices() {
    const response = await fetch('/api/notices/latest');
    const data = await response.json();

    if (data.code === 200) {
        renderNoticeCarousel(data.data);
    }
}

// 轮播展示
function renderNoticeCarousel(notices) {
    notices.forEach(notice => {
        console.log(`${notice.title}: ${notice.content}`);
    });
}
```
