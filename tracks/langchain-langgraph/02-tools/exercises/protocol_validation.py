from langchain.tools import tool
from langchain_core.messages import HumanMessage, SystemMessage, ToolMessage

from shared.llm import get_chat_model


@tool
def get_weather(city: str) -> str:
    """查询城市天气。city 用中文城市名，如 北京、上海。"""
    return f"{city}: 晴，22°C"


def call(model, messages):
    try:
        reply = model.invoke(messages)
        return f"成功: {reply.text}"
    except Exception as exc:
        return f"{type(exc).__name__}: {str(exc)[:180]}"


def main() -> None:
    model = get_chat_model()
    bound = model.bind_tools([get_weather])

    print("== 情况 A：构造 ToolMessage 时不传 tool_call_id ==")
    try:
        ToolMessage(content="北京: 晴")
        print("构造成功")
    except Exception as exc:
        print(f"本地报错 {type(exc).__name__}: {exc}")

    print("\n== 先让模型真的发起一次工具调用 ==")
    question = HumanMessage("北京今天天气怎么样？")
    first = bound.invoke([SystemMessage("需要时调用工具"), question])
    call_info = first.tool_calls[0]
    print("模型返回 tool_calls:", call_info)

    print("\n== 情况 B：漏掉 ToolMessage 直接再调模型 ==")
    print(call(model, [question, first]))

    print("\n== 情况 C：ToolMessage 的 id 填错 ==")
    wrong = ToolMessage(content="北京: 晴，22°C", tool_call_id="wrong_id")
    print(call(model, [question, first, wrong]))

    print("\n== 情况 D：id 正确（正常流程）==")
    right = ToolMessage(content="北京: 晴，22°C", tool_call_id=call_info["id"])
    print(call(model, [question, first, right]))


if __name__ == "__main__":
    main()
