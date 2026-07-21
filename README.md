# ai-chart-backend

AI 流水对话 - 后端

## 技术栈

- Python
- 向量化数据库
- Redis 缓存
- FastAPI
- Ollama

## 功能

实现流式 AI 对话：

1. **SSE 流式传输**：每轮对话生成 Session ID
2. **对话上下文记忆**：通过向量数据库实现内容向量化缓存
3. **大模型调用**：使用 Ollama 调用大模型

## 技术选型

| 组件 | 选型 | 说明 |
|------|------|------|
| Web 框架 | FastAPI | 异步支持、SSE 友好 |
| 向量数据库 | ChromaDB | 轻量嵌入式，无需额外部署 |
| 缓存 | Redis | Session 缓存、上下文缓存 |
| 大模型 | Ollama | 本地 LLM 推理 |
| Python | 3.11 | 稳定兼容 |

## 项目结构

```
ai-chart-backend/
├── app/
│   ├── __init__.py
│   ├── main.py                # FastAPI 应用入口
│   ├── config.py              # 配置管理（环境变量、连接参数）
│   ├── models/
│   │   ├── __init__.py
│   │   └── schemas.py         # Pydantic 请求/响应数据模型
│   ├── services/
│   │   ├── __init__.py
│   │   ├── llm_service.py     # Ollama 大模型调用服务
│   │   ├── vector_service.py  # ChromaDB 向量数据库服务
│   │   ├── redis_service.py   # Redis 缓存服务
│   │   └── chat_service.py    # 对话核心逻辑 + Session 管理
│   └── routers/
│       ├── __init__.py
│       └── chat.py            # 对话 API 路由（SSE 流式端点）
├── requirements.txt           # Python 依赖清单
├── .env.example               # 环境变量示例
└── README.md
```

## 快速开始

### 1. 创建虚拟环境并安装依赖

```bash
# 使用 Python 3.12 创建虚拟环境（系统默认 3.14 兼容性不佳）
python3.12 -m venv .venv

# 激活虚拟环境
source .venv/bin/activate

# 安装依赖
pip install -r requirements.txt
```

### 2. 配置环境变量

复制 `.env.example` 为 `.env`，按需修改：

```bash
cp .env.example .env
```

### 3. 启动前置服务

#### Ollama（大模型推理）

```bash
# 安装
brew install ollama

# 启动服务
ollama serve

# 首次拉取模型（模型名称需与 .env 中 OLLAMA_MODEL 一致）
ollama pull qwen2.5:7b

# 验证已下载的模型
ollama list
```

#### Redis（缓存服务）

```bash
# 安装
brew install redis

# 启动服务（后台运行）
brew services start redis

# 验证是否运行
redis-cli ping
# 返回 PONG 表示正常
```

### 4. 启动后端服务

```bash
uvicorn app.main:app --reload
```

服务启动后访问 `http://localhost:8000/docs` 查看 API 文档。

## 流程

```mermaid
flowchart TD
    A[客户端发起会话，携带本轮 prompt] --> B{请求头是否有 Session ID?}
    B -- 没有 --> C[生成 Session ID]
    C --> D[把 prompt 丢给大模型]
    D --> E[拿到大模型返回，拼接清洗]
    E --> F[返回客户端]
    B -- 有 --> G[根据 Session ID 去向量数据库匹配历史内容]
    G --> H{是否匹配到?}
    H -- 匹配到 --> I[返回历史内容]
    H -- 没匹配到 --> J[把本轮 prompt + 历史内容丢给大模型]
    J --> K[拿到大模型返回，拼接清洗]
    K --> L[返回客户端]
```
                                    