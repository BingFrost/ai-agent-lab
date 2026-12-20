# LangChain & LangGraph 学习轨道

## 目标
以官方文档为主线，掌握 LangChain v1（框架层）与 LangGraph v1（运行时层），能独立构建、调试、评测和部署 agent。

## 先建立整体认知

官方把开放栈分为三层（[Runtimes, frameworks, and harnesses](https://docs.langchain.com/oss/python/concepts/products)）：

- **LangGraph**：agent runtime，提供持久化、流式、human-in-the-loop、容错与低层编排控制
- **LangChain**：agent framework，构建在 LangGraph 之上，提供 `create_agent`、模型/消息/工具抽象、middleware 与集成
- **Deep Agents**：agent harness，更高层的预设工具、子代理、技能体系

本轨道聚焦 LangChain + LangGraph；Deep Agents 属于 harness 层，留到完成本轨道后选学或后续 `agent-harness` 轨道。context engineering、长期记忆与评测的专题深入留给后续 track，本轨道只建立第一版直觉。

## 学习方式

- **文档是索引不是清单**：每个模块区分「必读 / 查阅」，只精读 2–3 篇必读，其余遇问题再查。
- **预测—观察—解释**：动手前先写下预期的 state、工具调用序列或输出，跑完对比差异。
- **AI 是教练、评审和出题人**：让 Claude 出变体题、写测试、review diff、追问；核心代码自己写，脚手架可以生成但必须能逐行解释。
- **每模块交付标准**：可运行代码 + 至少 3 个失败/边界用例 + 一条 trace/日志分析 + 能脱稿讲清（向 Claude 复述，让它找漏洞）。
- **时间分配参考**：动手/调试/评测约 50%，精读概念约 25%，项目约 15%，笔记/复述约 10%；框架 API 靠查不靠背。
- 协作细则见仓库根目录 [CLAUDE.md](../../CLAUDE.md)。

## 官方资源入口

- 文档：[LangChain Python](https://docs.langchain.com/oss/python/langchain/overview) · [LangGraph Python](https://docs.langchain.com/oss/python/langgraph/overview)
- 教程索引：[Learn](https://docs.langchain.com/oss/python/learn)
- 课程：[LangChain Academy](https://academy.langchain.com/)
  - [Introduction to LangChain: Build AI Agents with Python](https://academy.langchain.com/courses/foundation-introduction-to-langchain-python)
  - [Introduction to LangGraph - Python](https://academy.langchain.com/courses/intro-to-langgraph)
  - [Introduction to Agent Observability & Evaluations](https://academy.langchain.com/courses/intro-to-langsmith)
  - [Improving Agents with Evals](https://academy.langchain.com/courses/improving-agents-with-evals)
- 版本说明：[What's new in LangChain v1](https://docs.langchain.com/oss/python/releases/langchain-v1) · [What's new in LangGraph v1](https://docs.langchain.com/oss/python/releases/langgraph-v1)

## 学习路线

### 阶段一：LangChain 核心（框架层）

- [ ] **00-setup** — 环境与首次调用
  - 必读：[Install](https://docs.langchain.com/oss/python/langchain/install) · [Quickstart](https://docs.langchain.com/oss/python/langchain/quickstart)
  - 动手：跑通 `00-setup/examples/hello_model.py`，对比 `.invoke()` 与 `.stream()`
  - 详见 [00-setup/README.md](00-setup/README.md)

- [ ] **01-langchain-basics** — Models、Messages、结构化输出、流式
  - 必读：[Models](https://docs.langchain.com/oss/python/langchain/models) · [Messages](https://docs.langchain.com/oss/python/langchain/messages)
  - 查阅：[Structured output](https://docs.langchain.com/oss/python/langchain/structured-output) · [Streaming](https://docs.langchain.com/oss/python/langchain/streaming)
  - 课程：Academy *Introduction to LangChain*（选看）
  - 动手：多轮消息对话 CLI；Pydantic 结构化抽取器
  - 说明：以跑通和建立概念为主，不深究各类模型集成

- [ ] **02-tools** — 工具定义与 tool calling
  - 必读：[Tools](https://docs.langchain.com/oss/python/langchain/tools)
  - 动手：定义计算/查询工具；多工具选择；对比不同工具描述和报错信息对模型行为的影响（工具描述就是 agent 的 API）
  - 说明：重点是工具设计与错误信息，定义语法一带而过

- [ ] **03-agents** — Agent、middleware、短期记忆、human-in-the-loop
  - 前置检查点：不借助框架手写一次 tool-calling loop（约 50 行），建立「框架只是包装」的坐标系
  - 必读：[Agents](https://docs.langchain.com/oss/python/langchain/agents) · [Middleware overview](https://docs.langchain.com/oss/python/langchain/middleware/overview) · [Short-term memory](https://docs.langchain.com/oss/python/langchain/short-term-memory) · [Human-in-the-loop](https://docs.langchain.com/oss/python/langchain/human-in-the-loop)
  - 查阅：[Built-in middleware](https://docs.langchain.com/oss/python/langchain/middleware/built-in) · [Custom middleware](https://docs.langchain.com/oss/python/langchain/middleware/custom) · [Runtime](https://docs.langchain.com/oss/python/langchain/runtime)
  - 动手：`create_agent` + 工具；自定义 middleware；`thread_id` 多轮记忆；工具调用审批；从本模块起每个 agent 都接入 tracing 并留存记录

- [ ] **04-rag** — 检索增强生成
  - 必读：[Build a semantic search engine](https://docs.langchain.com/oss/python/langchain/knowledge-base)
  - 查阅：[Chunk documents for retrieval](https://docs.langchain.com/oss/python/langchain/chunking) · [Improve retrieval quality](https://docs.langchain.com/oss/python/langchain/retrieval-optimization) · [RAG Agent](https://docs.langchain.com/oss/python/deepagents/rag)
  - 动手：对 `assets/` 文档搭最小 RAG；带引用的问答；构造问答对评估检索质量
  - 说明：只做端到端最小实现 + 评估，不深挖向量库选型与切分调参

### 阶段二：LangGraph 运行时（底层）

- [ ] **05-langgraph-basics** — Graph API 基础
  - 必读：[Thinking in the Graph API](https://docs.langchain.com/oss/python/langgraph/thinking-in-graph-api) · [Graph API overview](https://docs.langchain.com/oss/python/langgraph/graph-api) · [State](https://docs.langchain.com/oss/python/langgraph/graph-api-state) · [Control flow](https://docs.langchain.com/oss/python/langgraph/graph-api-control-flow)
  - 查阅：[Overview](https://docs.langchain.com/oss/python/langgraph/overview) · [Quickstart](https://docs.langchain.com/oss/python/langgraph/quickstart) · [Build checklist](https://docs.langchain.com/oss/python/langgraph/use-graph-api) · [Send and Command](https://docs.langchain.com/oss/python/langgraph/graph-api-send-command) · [Configure nodes](https://docs.langchain.com/oss/python/langgraph/graph-api-nodes) · [Workflows and agents](https://docs.langchain.com/oss/python/langgraph/workflows-agents)
  - 课程：Academy *Introduction to LangGraph*（选看）
  - 动手：用 `StateGraph` 实现最小 agent 循环，并与 03 的 `create_agent` 对照，弄清它编译出的图；prompt chaining、routing、parallelization、orchestrator-worker

- [ ] **06-langgraph-advanced** — 持久化、中断、流式、子图、容错
  - 必读：[Persistence](https://docs.langchain.com/oss/python/langgraph/persistence) · [Checkpointers](https://docs.langchain.com/oss/python/langgraph/checkpointers) · [Interrupts](https://docs.langchain.com/oss/python/langgraph/interrupts) · [Streaming](https://docs.langchain.com/oss/python/langgraph/streaming)
  - 查阅：[Stores](https://docs.langchain.com/oss/python/langgraph/stores) · [Memory](https://docs.langchain.com/oss/python/langgraph/add-memory) · [Time travel](https://docs.langchain.com/oss/python/langgraph/use-time-travel) · [Subgraphs](https://docs.langchain.com/oss/python/langgraph/use-subgraphs) · [Fault tolerance](https://docs.langchain.com/oss/python/langgraph/fault-tolerance)
  - 动手：SQLite checkpointer 多轮会话；`interrupt` 审批与恢复；流式模式对比；子图复用；从历史检查点分叉；交付含中断/恢复的失败用例与 trace 分析

- [ ] **07-multi-agent** — 多智能体与扩展能力
  - 必读：[Multi-agent](https://docs.langchain.com/oss/python/langchain/multi-agent) · [Subagents](https://docs.langchain.com/oss/python/langchain/multi-agent/subagents) · [Handoffs](https://docs.langchain.com/oss/python/langchain/multi-agent/handoffs)
  - 查阅：[Router](https://docs.langchain.com/oss/python/langchain/multi-agent/router) · [Skills](https://docs.langchain.com/oss/python/langchain/multi-agent/skills) · [Custom workflow](https://docs.langchain.com/oss/python/langchain/multi-agent/custom-workflow) · [MCP](https://docs.langchain.com/oss/python/langchain/mcp) · [Guardrails](https://docs.langchain.com/oss/python/langchain/guardrails) · [Long-term memory](https://docs.langchain.com/oss/python/langchain/long-term-memory)
  - 查阅教程：[Personal assistant with subagents](https://docs.langchain.com/oss/python/langchain/multi-agent/subagents-personal-assistant) · [Customer support with handoffs](https://docs.langchain.com/oss/python/langchain/multi-agent/handoffs-customer-support) · [Knowledge base with routing](https://docs.langchain.com/oss/python/langchain/multi-agent/router-knowledge-base) · [SQL assistant with skills](https://docs.langchain.com/oss/python/langchain/multi-agent/skills-sql-assistant)
  - 动手：至少实现两种多智能体模式；接入一个 MCP 工具；加输入/输出护栏，并做一次 prompt injection 或工具权限边界实践
  - 说明：重点是判断「什么时候不需要多 agent」；context engineering 与长期记忆只掌握 API 用法，专题深入留给后续 track

### 阶段三：质量与上线

- [ ] **08-production** — 测试、可观测性、评测、部署
  - 必读：[Test](https://docs.langchain.com/oss/python/langgraph/test) · [Observability](https://docs.langchain.com/oss/python/langgraph/observability)
  - 查阅：[Thinking in LangGraph](https://docs.langchain.com/oss/python/langgraph/thinking-in-langgraph) · [Local server](https://docs.langchain.com/oss/python/langgraph/local-server) · [Application structure](https://docs.langchain.com/oss/python/langgraph/application-structure) · [LangSmith Studio](https://docs.langchain.com/oss/python/langgraph/studio) · [Deploy](https://docs.langchain.com/oss/python/langgraph/deploy)
  - 课程：Academy *Introduction to Agent Observability & Evaluations*、*Improving Agents with Evals*
  - 动手：接入 tracing；建立最小评测集与 LLM-as-judge；本地跑起 LangGraph server/Studio
  - 说明：部署平台绑定较强，了解流程即可，不深入

## 综合项目节点

| 时机 | 项目 | 目的 |
| --- | --- | --- |
| 完成 04 后 | `projects/01-doc-qa-rag` | 串起 agent + 工具 + RAG + 检索评测 |
| 完成 07 后 | `projects/02-research-agent` 或 `projects/03-support-agent` | LangGraph 编排 + 多 agent + 记忆/审批/护栏 |
| 完成 08 后 | 给所选项目补 tracing、测试与评测 | 达到可演示、可上线的标准 |

## 选学（完成主线后）

- **Deep Agents**：[Quickstart](https://docs.langchain.com/oss/python/deepagents/quickstart) · [Academy 课程](https://academy.langchain.com/courses/foundation-introduction-to-deepagents)
- **Functional API**：[Overview](https://docs.langchain.com/oss/python/langgraph/functional-api)（需要包装外部工作流时再看）
- **官方教程合集**：[Learn](https://docs.langchain.com/oss/python/learn)（含 custom RAG agent、custom SQL agent、SQL/voice agent 等）
- **前端与生成式 UI**：首轮不学，需要做界面时再看文档 Frontend 部分

## 运行方式

```bash
# 首次：在仓库根目录
uv sync

# 每个示例：在本轨道目录
cd tracks/langchain-langgraph
uv run python 00-setup/examples/hello_model.py
```

模块目录内约定：`README.md` 为任务书，`examples/` 跟敲示例，`exercises/` 练习，`solutions/` 参考答案（随进度创建）。
