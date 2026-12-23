# 02 Tools

## 目标
掌握工具定义与 tool calling 的基本流程，理解「工具描述就是 agent 的 API」，以及错误信息如何影响模型行为。

## 关键概念
- `@tool` 定义工具：函数名、类型标注、docstring 决定工具 schema 与描述
- `model.bind_tools([...])` 把工具声明交给模型
- 模型返回 `AIMessage.tool_calls`（name / args / id），**不会自己执行工具**
- 由调用方执行工具，并把结果以 `ToolMessage(tool_call_id=...)` 回传
- 工具报错、参数非法、工具不存在时的处理

## 必读 / 查阅
- 必读：[Tools](https://docs.langchain.com/oss/python/langchain/tools)

## 动手
1. 定义计算类与查询类工具，用 `bind_tools` + 手动执行 tool_calls 跑通完整循环
2. 对比不同工具描述对模型选择工具和参数的影响
3. 对比粗糙报错信息与可操作的报错信息对模型后续行为的影响
4. 构造并记录至少 3 个失败/边界用例（未知工具、参数非法、工具抛异常）

## 完成标准
- 上述任务可运行，代码位于本模块的 `examples/` 或 `exercises/`
- 至少 3 个失败/边界用例有实际运行记录
- 能脱稿讲清：模型只产出调用意图、谁来执行、结果如何回传、描述与报错为什么重要

## 目录
- `examples/` 跟敲示例，`exercises/` 练习，`solutions/` 参考答案（随进度创建）
