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
                                    