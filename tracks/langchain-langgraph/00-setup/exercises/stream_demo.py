from shared.llm import get_chat_model

QUESTION = "用一句话解释什么是 AI Agent。"


def main() -> None:
    model = get_chat_model()

    print("=== invoke ===")
    full = model.invoke(QUESTION)
    print("type:", type(full).__name__)
    print("content:", repr(full.content))
    print("text:", full.text)

    print("\n=== stream ===")
    chunks = []
    for i, chunk in enumerate(model.stream(QUESTION)):
        if i == 0:
            print("first chunk type:", type(chunk).__name__)
            print("first chunk repr:", repr(chunk))
            print("first chunk content:", repr(chunk.content))
        chunks.append(chunk)
        print(f"[{i}] {chunk.content!r}", flush=True)

    print("\n=== compare ===")
    merged = chunks[0]
    for chunk in chunks[1:]:
        merged = merged + chunk
    concat = "".join(str(c.content) for c in chunks)
    print("chunk count:", len(chunks))
    print("merged type:", type(merged).__name__)
    print("merged content == concat:", merged.content == concat)
    print("merged text == invoke text:", merged.text == full.text, "(two separate generations, text may differ)")
    print("merged content:", repr(merged.content))
    print("invoke content:", repr(full.content))


if __name__ == "__main__":
    main()
