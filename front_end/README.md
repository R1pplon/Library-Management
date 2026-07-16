# 图书管理系统 - 前端架构与开发指导规范文档

## 1. 项目概述

本项目是一个基于 Web 的图书管理系统，采用前后端分离架构。前端负责用户交互、数据展示与业务逻辑处理，后端提供 RESTful API 接口。

后端 API 接口详情
[API.md](./API.md)
[API.openapi.yaml](./API.openapi.yaml)

[页面要求](./页面要求.md)

### 1.1 技术选型

* **核心框架**: Vue 3 (Composition API)
* **开发语言**: TypeScript
* **构建工具**: Vite
* **UI 组件库**: Element Plus
* **路由管理**: Vue Router 4
* **状态管理**: Pinia
* **HTTP 客户端**: Axios
* **图表可视化**: ECharts
* **代码规范**: ESLint + Prettier

### 1.2 核心目标

* **模块化**: 代码按功能模块划分，降低耦合。
* **类型安全**: 全面使用 TypeScript，减少运行时错误。
* **可维护性**: 统一的代码风格和目录结构。
* **高性能**: 利用 Vite 的构建优势和按需加载策略。

---

## 2. 项目架构设计

### 2.1 整体分层架构

系统采用经典的 **MVVM** 架构模式，分为以下四层：

1. **视图层**: 负责页面结构展示和用户交互。
2. **业务逻辑层**: 处理页面状态、表单验证、组件复用逻辑。
3. **数据层**: 负责与后端 API 通信，统一管理 HTTP 请求和响应。
4. **基础设施层**: 提供通用工具函数、常量定义、类型声明等。

### 2.2 标准目录结构

为了保证项目结构的清晰和规范，所有开发人员必须遵守以下目录结构：

```text
src/
├── assets/                # 静态资源
│   ├── images/            # 图片资源
│   ├── styles/            # 全局样式 (variables.scss, common.scss, reset.scss)
│   └── icons/             # SVG 图标
├── components/            # 全局组件
│   ├── Common/            # 通用组件 (PageLayout, DataTable, SearchForm)
│   ├── Business/          # 业务组件 (BookCard, UserTag, StatusBadge)
│   └── Base/              # 基础组件 (封装 Element Plus 组件)
├── composables/           # 组合式函数 (Hooks)
│   ├── useTable.ts        # 表格数据、分页逻辑封装
│   ├── useForm.ts         # 表单提交逻辑封装
│   └── useAuth.ts         # 权限相关逻辑
├── layouts/               # 布局组件
│   ├── DefaultLayout.vue  # 默认布局 (公共页面)
│   ├── AdminLayout.vue    # 管理端布局 (侧边栏 + 顶栏)
│   └── UserLayout.vue     # 用户端布局 (简化布局)
├── router/                # 路由配置
│   ├── index.ts           # 路由主入口
│   ├── modules/           # 路由模块拆分
│   └── guards.ts          # 路由守卫
├── services/              # API 服务层
│   ├── request.ts         # Axios 实例与拦截器配置
│   ├── types.ts           # API 通用类型定义
│   └── modules/           # 按 API 模块拆分 (auth.ts, user.ts, admin.ts...)
├── stores/                # 状态管理
│   ├── index.ts
│   ├── modules/
│   │   ├── app.ts         # 应用全局状态
│   │   └── user.ts        # 用户/认证状态
├── types/                 # 全局 TypeScript 类型定义
│   ├── global.d.ts        # 全局声明
│   ├── components.d.ts    # 组件类型声明
│   └── env.d.ts           # 环境变量类型
├── utils/                 # 工具函数库
│   ├── validate.ts        # 验证规则
│   ├── format.ts          # 数据格式化
│   ├── storage.ts         # 本地存储封装
│   └── permission.ts      # 权限判断函数
├── views/                 # 页面视图组件
│   ├── public/            # 公共页面
│   ├── admin/             # 管理员模块页面
│   └── user/              # 用户模块页面
├── App.vue                # 根组件
└── main.ts                # 应用入口
```

---

## 3. 核心技术规范

### 3.1 路由设计

采用**嵌套路由**与**懒加载**策略，将页面挂载到不同的布局组件下。

* **路由守卫 (`guards.ts`)**:
  * **全局前置守卫 (`beforeEach`)**:
        1. 判断目标路由是否在白名单中（如登录页）。
        2. 检查用户登录状态（检查 Pinia Store 中的 Token 或 Cookie 状态）。
        3. 未登录且需要权限：重定向至登录页。
        4. 已登录访问登录页：重定向至首页。
        5. **权限校验**: 若路由 `meta` 定义了 `roles`，检查用户角色是否匹配。不匹配则跳转至 403 页面或首页。
* **路由模块化**:
  * `router/modules/admin.ts`: 管理员相关路由（`/dashboard`, `/admin/book` 等）。
  * `router/modules/user.ts`: 用户相关路由（`/user/book/query` 等）。
  * `router/modules/public.ts`: 公共路由（`/index`, `/login` 等）。

### 3.2 状态管理

使用 Pinia 进行状态管理，按业务模块拆分 Store。

* **`useAppStore`**:
  * 侧边栏折叠状态 (`sidebarCollapsed`)
  * 设备类型 (`device`: mobile/desktop)
* **`useUserStore`**:
  * 用户信息 (`userInfo`: id, username, roles, avatar)
  * 登录状态 (`isLogin`)
  * Actions: `login`, `logout`, `getUserInfo`
* **`useTagsViewStore`** (可选):
  * 管理顶部多标签页状态。

### 3.3 API 请求封装

所有后端交互必须通过 `services/request.ts` 统一封装的 Axios 实例进行。

* **请求拦截器**:
  * 虽然 Token 主要由 Cookie 管理，但可以在此处添加 `timestamp` 防止缓存。
  * 显示全局 Loading（根据配置决定）。
* **响应拦截器**:
  * **统一结构处理**: 解析 `{ code, msg, data }` 结构。
  * **状态码处理**:
    * `200`: 返回 `data`。
    * `401`: 调用 `useUserStore.logout()`，跳转登录页，提示“登录失效”。
    * `403`: 提示“无权限”。
    * `500`: 提示“服务器错误”。
  * **业务错误**: `code !== 200` 时，使用 Element Plus `ElMessage.error(msg)` 提示。

### 3.4 组件开发规范

#### 3.4.1 通用组件

位于 `src/components/Common`，应具备高复用性。

* **`DataTable`**: 封装 `el-table`，集成分页、多选、排序、加载状态。Props 接收 `columns` (列定义) 和 `api` (数据请求函数)。
* **`SearchForm`**: 封装 `el-form`，支持动态渲染搜索字段，并提供“查询”和“重置”方法。
* **`UploadImage`**: 封装图片上传逻辑（阿里云 OSS 或本地上传），返回 URL。

#### 3.4.2 业务组件

位于 `src/components/Business`，与具体业务强相关。

* **`BookCard`**: 展示图书封面、标题、评分，用于图书列表。
* **`BorrowStatus`**: 根据状态码 (0,1,2) 显示不同颜色的 Tag (未到期-绿色, 逾期-红色, 已归还-灰色)。

#### 3.4.3 命名规范

* **文件名**: PascalCase (如 `UserList.vue`)
* **组件名**: PascalCase，与文件名一致。
* **变量/函数**: camelCase (如 `getUserInfo`, `isLoading`)
* **常量**: UPPER_SNAKE_CASE (如 `BASE_API_URL`, `MAX_SIZE`)

### 3.5 Composables (组合式函数)

抽取可复用的逻辑到 `src/composables`。

* **`useTable`**:
  * 接收 API 函数。
  * 返回 `tableData`, `loading`, `pagination`, `handleSearch`, `handleReset`, `handlePageChange`。
  * 自动处理分页逻辑和初始加载。
* **`useDialog`**:
  * 管理弹窗的 `visible` 状态。
  * 提供 `open` 和 `close` 方法。

---

## 4. 功能模块实现指导

### 4.1 管理员模块

#### 4.1.1 仪表盘

* **布局**: 使用栅格系统 (`el-row`, `el-col`) 布局 5 个图表。
* **实现**: 引入 ECharts，封装 `useEcharts` composable。
* **数据**: 调用 `/admin/dashboard` 接口，获取统计数据。
* **图表**:
  * 出版社数量 (柱状图)
  * 图书状态 (饼图)
  * 分类数量 (柱状图)
  * 借阅 Top10 (柱状图)
  * 评分 Top10 (柱状图)

#### 4.1.2 增删改查 (CRUD) 模块

**涉及页面**: 出版社、作者、分类、图书、用户、公告管理。

* **统一结构**:
  * 顶部：搜索框 + 新增按钮。
  * 中部：表格 (操作列含编辑、删除)。
  * 底部：分页器。
* **实现步骤**:
    1. 定义 `columns` 数组配置表格列。
    2. 使用 `useTable` composable 调用对应的 API (如 `/admin/books`)。
    3. 新增/编辑：封装 `UpsertDialog` 组件，复用 `el-form`。
    4. 删除：调用 API，成功后刷新列表 (`useTable` 返回的 `refresh` 方法)。

#### 4.1.3 借阅与审计管理

* **借阅管理**: 表格需展示“用户名”、“图书名”、“借阅时间”、“状态”。操作列含“确认归还”、“标记挂失”。
* **审计管理**: 只读列表，重点展示操作人和 IP 地址。

### 4.2 用户模块

#### 4.2.1 图书查询 (`/user/book/query`)

* **入口**: 用户首页或顶部导航。
* **搜索**: 支持关键词、分类筛选。
* **操作**: 表格行操作包含“收藏”、“借阅”。
* **借阅逻辑**: 点击借阅 -> 调用 `POST /user/borrows` -> 成功提示 -> 刷新借阅列表状态。

#### 4.2.2 借阅管理 (`/user/book/borrow`)

* **展示**: “借阅时间”、“应还时间”、“状态”。
* **操作**: “申请归还” (调用 `POST /user/borrows/{id}/return`)。
* **注意**: “归还”和“挂失”的最终确认由管理员操作。

### 4.3 公共模块

* **登录 (`/login`)**:
  * 表单验证用户名、密码。
  * 调用 `POST /auth/login`。
  * 成功后保存用户信息到 Store，跳转至首页（根据角色判断跳转 Admin 或 User 首页）。
* **首页 (`/index`)**:
  * 展示欢迎语、用户角色。
  * 调用 `GET /api/notices/latest` 展示最新 5 条公告。
  * 点击公告跳转详情弹窗。

---

## 5. 开发流程与约定

1. **分支管理**:
    * `master/main`: 生产环境分支。
    * `develop`: 开发主分支。
    * `feature/*`: 功能分支 (如 `feature/book-management`)。
2. **Git 提交规范**:
    * `feat`: 新功能
    * `fix`: 修复 bug
    * `style`: 样式修改不影响逻辑
    * `refactor`: 重构
    * `docs`: 文档更新
3. **代码审查**:
    * 所有代码合并前必须经过 Code Review。
    * 重点检查：类型定义是否完整、错误处理是否健壮、组件是否过度耦合。

---

## 6. 部署与构建

### 6.1 环境变量

在项目根目录创建 `.env.development` 和 `.env.production`。

```bash
# .env.development
VITE_APP_TITLE = 图书管理系统-开发环境
VITE_APP_BASE_API = http://localhost:5000
# .env.production
VITE_APP_TITLE = 图书管理系统
VITE_APP_BASE_API = https://api.yourdomain.com
```

### 6.2 构建优化

* **路由懒加载**: 所有路由组件使用 `() => import()` 方式引入。
* **CDN 加速**: 生产环境下，将 `vue`, `element-plus`, `axios`, `echarts` 等大体积库通过 CDN 引入，减少打包体积。
* **Gzip 压缩**: Vite 配置 `vite-plugin-compression` 开启 gzip。
* **图片压缩**: 构建前对 `assets/images` 中的图片进行压缩。
