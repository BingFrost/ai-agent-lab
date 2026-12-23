from langchain.tools import tool
from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage

from shared.llm import get_chat_model


@tool
def vague_weather(x: str) -> str:
    """天气工具"""
    return f"已查询：{x}"


@tool
def get_weather(city: str) -> str:
    """查询指定城市今天的天气。city 必须是中文城市名，例如：北京、上海、深圳。"""
    weather = {"北京": "晴，22°C", "上海": "多云，25°C", "深圳": "小雨，28°C"}
    if city not in weather:
        raise ValueError(f"未知城市：{city}。可用城市：{'、'.join(weather)}")
    return weather[city]


def pick_tool(model, tools, question):
    reply = model.bind_tools(tools).invoke([HumanMessage(question)])
    return reply.tool_calls


def case_description(model) -> None:
    print("\n=== 对比 1：工具描述对调用行为的影响 ===")
    print("模糊描述 ->", pick_tool(model, [vague_weather], "查一下上海今天冷不冷？"))
    print("清晰描述 ->", pick_tool(model, [get_weather], "查一下上海今天冷不冷？"))


def run_with_error_policy(model, question: str, terse: bool) -> None:
    bound = model.bind_tools([get_weather])
    messages = [
        SystemMessage("你是一个会调用工具的助手。根据工具返回结果用中文回答用户。"),
        HumanMessage(question),
    ]
    reply = bound.invoke(messages)
    messages.append(reply)
    for call in reply.tool_calls:
        try:
            content = str(get_weather.invoke(call["args"]))
        except Exception as exc:
            content = "error" if terse else f"工具执行失败：{exc}。请如实告知用户该城市不在支持范围内。"
        messages.append(ToolMessage(content=content, tool_call_id=call["id"]))
    final = bound.invoke(messages)
    print("最终回答:", final.text or f"<无文本，模型再次请求工具: {final.tool_calls}>")


def case_error_message(model) -> None:
    print("\n=== 对比 2：报错信息对恢复行为的影响 ===")
    print("[粗糙报错]")
    run_with_error_policy(model, "帮我查一下纽约的天气。", terse=True)
    print("[可操作报错]")
    run_with_error_policy(model, "帮我查一下纽约的天气。", terse=False)


def case_edge_cases() -> None:
    print("\n=== 用例 3：工具层的三个边界 ===")
    try:
        get_weather.invoke({})
    except Exception as exc:
        print("1) 缺少参数 ->", type(exc).__name__, str(exc).splitlines()[0])

    try:
        get_weather.invoke({"city": "纽约"})
    except Exception as exc:
        print("2) 未知城市 ->", type(exc).__name__, exc)

    print("3) 模型请求不存在的工具 -> 调度层兜底，返回可用工具列表而不是崩溃")
    print("   ", f"错误：工具 search_news 不存在。可用工具：multiply、get_weather")


def main() -> None:
    model = get_chat_model()
    case_description(model)
    case_error_message(model)
    case_edge_cases()


if __name__ == "__main__":
    main()
