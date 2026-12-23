from langchain.tools import tool
from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage

from shared.llm import get_chat_model


@tool
def multiply(a: float, b: float) -> float:
    """计算两个数字的乘积。参数 a 和 b 都需要是数字。"""
    return a * b


@tool
def get_weather(city: str) -> str:
    """查询指定城市今天的天气。city 必须是中文城市名，例如：北京、上海、深圳。"""
    weather = {"北京": "晴，22°C", "上海": "多云，25°C", "深圳": "小雨，28°C"}
    if city not in weather:
        raise ValueError(f"未知城市：{city}。可用城市：{'、'.join(weather)}")
    return weather[city]


TOOLS = [multiply, get_weather]
TOOL_MAP = {t.name: t for t in TOOLS}


def run_query(question: str) -> None:
    model = get_chat_model()
    bound = model.bind_tools(TOOLS)
    messages = [
        SystemMessage("你是一个会调用工具的助手。需要时调用工具，拿到结果后用中文简洁回答。"),
        HumanMessage(question),
    ]

    reply = bound.invoke(messages)
    print("模型返回的 tool_calls:", reply.tool_calls)
    messages.append(reply)

    for call in reply.tool_calls:
        tool_fn = TOOL_MAP.get(call["name"])
        if tool_fn is None:
            content = f"错误：工具 {call['name']} 不存在。可用工具：{'、'.join(TOOL_MAP)}"
        else:
            try:
                content = str(tool_fn.invoke(call["args"]))
            except Exception as exc:
                content = f"工具执行失败：{exc}"
        print(f"执行 {call['name']}({call['args']}) -> {content}")
        messages.append(ToolMessage(content=content, tool_call_id=call["id"]))

    final = model.invoke(messages)
    print("最终回答:", final.text)


if __name__ == "__main__":
    run_query("北京今天天气怎么样？顺便计算 23 * 17。")
