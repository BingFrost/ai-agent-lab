# Tool Calling 消息协议与校验分层

日期：2026-12-23

## 核心规则
`assistant` 消息带 `tool_calls` 时，后面必须紧跟对应数量的 `tool` 消息（`ToolMessage`），每条用 `tool_call_id` 与调用一一配对；**工具成功或失败都必须回传**。

```python
for call in reply.tool_calls:
    content = run_tool_or_error(call)
    messages.append(ToolMessage(content=content, tool_call_id=call["id"]))
```

## 消息元素与角色

| 元素 | 作用 | 类比 |
| --- | --- | --- |
| `name` | 调哪个工具 | 货物名称 |
| `args` | 工具入参 | 货品参数 |
| `id` | 本次调用的唯一标识 | 运单号 |
| `ToolMessage` | 执行结果（或错误信息） | 带回运单号的回执 |

记忆口诀：**有单必有回，一回对一单，成败都要回，单号不能错。**

为什么 `id` 不能只靠 `name`：同一轮可以同时调用同一个工具多次（如查北京和上海），只有 `id` 能区分每次调用对应的结果。

## 校验分层（实测）
例子见 `tracks/langchain-langgraph/02-tools/exercises/protocol_validation.py`。

1. **单条消息字段：LangChain 本地校验**
   - `ToolMessage(content="...")` 不传 `tool_call_id` → 构造时本地报错 `KeyError: 'tool_call_id'`，请求发不出去。
2. **消息序列配对：模型服务端校验**
   - 漏掉 `ToolMessage` 直接再调模型 → 服务端返回 400：`An assistant message with 'tool_calls' must be followed by tool messages responding to each 'tool_call_id'. (insufficient tool messages following tool_calls message)`
   - `tool_call_id` 填错 → 服务端返回 400：`The following tool_call_ids did not have response messages: wrong_id`
   - `tool_call_id` 与模型返回的 `call["id"]` 一致 → 正常继续并得到最终回答。

LangChain 只校验单条消息对象自身字段；跨消息的对话协议不变量由模型 API 服务端检查。

## 实践规则
- 手写循环：每个 `tool_calls` 都用 `call["id"]` 回传 `ToolMessage`，出错也走同一条路；同时给循环设最大轮数和超时。
- 保留模型返回的原始 `AIMessage` 对象，不要手工重建带 `tool_calls` 的 assistant 消息。
- 服务商可能有额外协议要求：实测 DeepSeek thinking 模式下手工伪造带 `tool_calls` 的 `AIMessage` 会因缺少 `reasoning_content` 报 400；用 `bind_tools` 正常产生的消息没有这个问题。
- 使用 `create_agent` 等框架时，配对逻辑由框架自动处理；但调试 agent 时仍要按这套协议检查消息历史。
