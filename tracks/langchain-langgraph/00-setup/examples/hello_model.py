from shared.llm import get_chat_model


def main() -> None:
    model = get_chat_model()
    reply = model.invoke("用一句话解释什么是 AI Agent。")
    print(reply.text)


if __name__ == "__main__":
    main()
