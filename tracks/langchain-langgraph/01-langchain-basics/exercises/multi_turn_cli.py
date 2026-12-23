from langchain_core.messages import HumanMessage, SystemMessage

from shared.llm import get_chat_model

SYSTEM_PROMPT = "你是一个简洁的中文助手。"


def main() -> None:
    model = get_chat_model()
    messages = [SystemMessage(SYSTEM_PROMPT)]
    print("多轮对话开始，输入 exit 退出。")

    while True:
        try:
            user_input = input("你: ").strip()
        except (EOFError, KeyboardInterrupt):
            print()
            break
        if not user_input:
            continue
        if user_input in {"exit", "quit", "/exit"}:
            break

        messages.append(HumanMessage(user_input))
        reply = model.invoke(messages)
        messages.append(reply)
        print(f"AI: {reply.text}")
        print(f"    (当前上下文共 {len(messages)} 条消息)")


if __name__ == "__main__":
    main()
