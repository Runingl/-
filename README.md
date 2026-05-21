# 今日头条新闻管理系统

一个基于 Vue 3 + FastAPI 的全栈新闻管理系统，支持新闻浏览、搜索、收藏、历史记录等功能。

## 技术栈

### 前端
- **Vue 3** - 渐进式 JavaScript 框架
- **Vite** - 下一代前端构建工具
- **Pinia** - Vue 3 官方状态管理库
- **Vue Router** - 官方路由管理器
- **Axios** - HTTP 客户端
- **Element Plus** - 基于 Vue 3 的组件库

### 后端
- **FastAPI** - 现代高性能 Python Web 框架
- **SQLAlchemy** - Python ORM 工具
- **MySQL** - 关系型数据库
- **Redis** - 缓存数据库
- **Uvicorn** - ASGI 服务器

## 项目结构

```
toutiao/
├── toutiao_vue/              # 前端项目
│   ├── src/
│   │   ├── api/             # API 接口定义
│   │   ├── components/      # 公共组件
│   │   ├── config/          # 配置文件
│   │   ├── router/          # 路由配置
│   │   ├── stores/          # Pinia 状态管理
│   │   ├── utils/           # 工具函数
│   │   ├── views/           # 页面组件
│   │   └── App.vue          # 根组件
│   ├── package.json
│   └── vite.config.js
│
├── toutiao_fastapi/         # 后端项目
│   ├── config/             # 配置管理
│   ├── crud/               # 数据库操作
│   ├── models/             # 数据模型
│   ├── routers/            # 路由定义
│   ├── schemas/            # Pydantic 模型
│   ├── utils/              # 工具函数
│   ├── main.py             # 应用入口
│   └── .env                # 环境配置
│
└── README.md
```

## 环境要求

- Node.js >= 18.0.0
- Python >= 3.9
- MySQL >= 8.0
- Redis >= 6.0

## 安装与配置

### 1. 后端配置

#### 安装依赖
```bash
cd toutiao_fastapi
python -m venv .venv
.venv\Scripts\activate  # Windows
# source .venv/bin/activate  # Linux/Mac
pip install -r requirements.txt
```

#### 配置环境变量
编辑 `toutiao_fastapi/.env` 文件：
```env
DATABASE_URL=mysql+aiomysql://root:your_password@localhost:3306/news_app
REDIS_HOST=localhost
REDIS_PORT=6379
REDIS_DB=0
```

#### 初始化数据库
```bash
python create_news_tables.py
```

### 2. 前端配置

#### 安装依赖
```bash
cd toutiao_vue
npm install
```

#### 配置环境变量（可选）
创建 `.env` 文件：
```env
VITE_API_BASE_URL=http://localhost:8000
```

## 运行项目

### 启动 Redis（可选但推荐）
**Windows:**
```bash
# 下载 Windows 版 Redis: https://github.com/microsoftarchive/redis/releases
# 解压后运行
redis-server.exe
```

**Linux/Mac:**
```bash
# 使用系统服务
sudo systemctl start redis
# 或直接运行
redis-server
```

### 启动后端服务
```bash
cd toutiao_fastapi
.venv\Scripts\activate  # Windows
python main.py
```
后端服务将在 http://localhost:8000 启动

> 注意：如果 Redis 未启动，后端会显示"设置缓存失败"的警告，但不影响基本功能。

### 启动前端服务
```bash
cd toutiao_vue
npm run dev
```
前端服务将在 http://localhost:5173 启动

## API 文档

启动后端服务后，访问以下地址查看 API 文档：
- Swagger UI: http://localhost:8000/docs
- ReDoc: http://localhost:8000/redoc

## 主要功能

### 新闻管理
- ✅ 新闻列表展示
- ✅ 新闻详情查看
- ✅ 新闻分类筛选
- ✅ 新闻搜索
- ✅ 发布新闻
- ✅ 编辑新闻
- ✅ 删除新闻

### 用户系统
- ✅ 用户注册
- ✅ 用户登录
- ✅ 用户信息管理
- ✅ 密码修改

### 互动功能
- ✅ 新闻收藏
- ✅ 取消收藏
- ✅ 收藏列表
- ✅ 浏览历史
- ✅ 历史记录管理

## 开发说明

### 前端开发规范
- 使用 Composition API 编写组件
- 采用模块化 API 调用方式
- 统一使用 `src/config` 管理常量配置
- 使用 Pinia 进行状态管理
- 遵循 ESLint 代码规范

### 后端开发规范
- 使用异步编程（async/await）
- 采用 CRUD 分层架构
- 使用 Pydantic 进行数据验证
- 统一异常处理和响应格式
- 使用日志记录关键操作

## 常见问题

### 1. 数据库连接失败
检查 MySQL 服务是否启动，确认 `.env` 中的数据库配置正确。

### 2. 前端跨域问题
开发环境下，Vite 已配置代理转发到后端端口，无需额外配置。

### 3. Redis 连接失败
确保 Redis 服务已启动，检查端口配置是否正确。

## 测试账号

```
用户名：testuser
密码：123456
```

## 许可证

MIT License

## 联系方式

如有问题，请提交 Issue 或联系开发者。
