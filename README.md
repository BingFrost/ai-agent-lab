# AI Agent Lab

系统学习 AI Agent 开发的学习仓库：按专题（track）组织，每个专题内按阶段模块推进，配合可运行示例与练习。

## 目录结构

```text
tracks/                       # 学习主线：一个专题一个目录
  langchain-langgraph/        # 当前轨道：LangChain v1 + LangGraph v1
projects/                     # 跨专题综合项目
shared/                       # 跨轨道复用：配置、模型工厂
```

`notes/`、`reference/`、`assets/` 用到时再创建。

## 学习地图

| 轨道 | 状态 | 说明 |
| --- | --- | --- |
| [langchain-langgraph](tracks/langchain-langgraph/README.md) | 进行中 | LangChain v1 高层 API → LangGraph v1 运行时 → 生产化 |
| context-engineering | 待开始 | 上下文窗口管理、压缩、缓存、检索注入 |
| memory-systems | 待开始 | 短期/长期记忆、存储与召回策略 |
| agent-harness | 待开始 | 工具循环、沙箱、权限、可观测性的外围框架 |
| evals | 待开始 | 评测集、LLM-as-judge、回归测试 |

进度以各轨道 README 的勾选表为准。

## 快速开始

```bash
cp .env.example .env        # 填入模型 API Key
uv sync                     # 在仓库根安装 workspace 依赖
cd tracks/langchain-langgraph
uv run python 00-setup/examples/hello_model.py
```
