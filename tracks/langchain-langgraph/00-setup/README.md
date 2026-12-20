# 00 Setup

## 目标
- 跑通环境：根目录 `.env`、uv workspace、`shared` 模型工厂
- 完成第一次模型调用，并观察流式输出

## 关键概念
- Chat Model 的输入输出：Messages
- `.invoke()` 与 `.stream()` 的区别

## 完成标准
- 按仓库 README 快速开始跑通 `examples/hello_model.py`
- 能说出模型名、`base_url`、API Key 分别从哪里读取

## 示例
- `examples/hello_model.py` — 调用 `shared.llm.get_chat_model` 并打印回复
