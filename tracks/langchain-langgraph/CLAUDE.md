# tracks/langchain-langgraph

## 技术基线
- Python 3.11+；依赖见本目录 `pyproject.toml`，公共模型入口为 `shared.llm.get_chat_model`。
- 以 LangChain v1 与 LangGraph v1 的 API 为准：`create_agent`、middleware、`StateGraph`、checkpointer、`interrupt` 等。
- 避免把已弃用的旧 API（如 `LLMChain`、`ConversationBufferMemory`）当作推荐写法；仅在讲历史或迁移时提及。
- 不确定的 API 签名与参数先查官方文档，不要凭记忆编造。

## 模块约定
- 模块目录命名：`NN-topic`（如 `03-rag`）；README 写目标、关键概念与完成标准。
- 模块内按需创建 `examples/`、`exercises/`、`solutions/`。
- 示例保持单文件可运行，从本目录执行：`uv run python 03-rag/examples/xxx.py`。
- 复用配置与模型创建，不重复写 `.env` 解析和 API Key 读取。
