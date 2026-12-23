# 01 LangChain Basics

## 目标
掌握 Chat Model 的输入输出约定（Messages），能完成多轮对话、结构化输出与流式输出。

## 关键概念
- Messages：System / Human / AI（以及后续的 Tool）消息的角色与承载内容
- 上下文由调用方传入：模型本身无状态，多轮对话靠消息列表携带历史
- 结构化输出：`with_structured_output` + Pydantic schema
- 流式输出的增量语义（invoke vs stream 的返回形态差异）

## 必读 / 查阅
- 必读：[Models](https://docs.langchain.com/oss/python/langchain/models) · [Messages](https://docs.langchain.com/oss/python/langchain/messages)
- 查阅：[Structured output](https://docs.langchain.com/oss/python/langchain/structured-output) · [Streaming](https://docs.langchain.com/oss/python/langchain/streaming)
- 课程：Academy *Introduction to LangChain*（选看）

## 动手
1. 多轮消息对话 CLI：手动维护消息列表，不依赖 Agent 或内置 memory
2. 用 Pydantic + `with_structured_output` 写一个信息抽取器
3. 构造并记录至少 3 个失败/边界用例（如：不带历史时模型遗忘前文、结构化输出缺字段/类型不符、流式输出中的空 chunk）

## 完成标准
- 上述任务可运行，代码位于本模块的 `examples/` 或 `exercises/`
- 至少 3 个失败/边界用例有实际运行记录
- 能脱稿讲清：消息类型与角色、多轮上下文如何传递、结构化输出大致如何实现、invoke 与 stream 的区别

## 目录
- `examples/` 跟敲示例，`exercises/` 练习，`solutions/` 参考答案（随进度创建）
