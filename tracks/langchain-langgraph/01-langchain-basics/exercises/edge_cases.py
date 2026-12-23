from langchain_core.messages import HumanMessage, SystemMessage
from pydantic import BaseModel, Field

from shared.llm import get_chat_model

SYSTEM_PROMPT = "你是一个简洁的中文助手。"


class Person(BaseModel):
    name: str = Field(description="姓名")
    age: int = Field(description="年龄")
    city: str = Field(description="所在城市")


class PersonNullable(BaseModel):
    name: str = Field(description="姓名")
    age: int | None = Field(default=None, description="年龄；原文未提及则填 null，禁止猜测")
    city: str | None = Field(default=None, description="所在城市；原文未提及则填 null，禁止猜测")


def case_no_history(model) -> None:
    print("\n=== 用例 1：不带历史，模型会遗忘前文 ===")
    first = "请记住：我叫张三，正在学习 AI Agent 开发。"
    follow_up = "我叫什么名字？我在学习什么？"

    with_history = [
        SystemMessage(SYSTEM_PROMPT),
        HumanMessage(first),
        model.invoke([SystemMessage(SYSTEM_PROMPT), HumanMessage(first)]),
        HumanMessage(follow_up),
    ]
    without_history = [SystemMessage(SYSTEM_PROMPT), HumanMessage(follow_up)]

    print("带历史 ->", model.invoke(with_history).text)
    print("无历史 ->", model.invoke(without_history).text)


def case_missing_fields(model) -> None:
    print("\n=== 用例 2：结构化输出遇到缺失字段 ===")
    text = "王五最近在学画画，具体年龄和城市都没有提到。"
    prompt = f"从这段文本中抽取人物信息，原文没有的信息不要编造：{text}"

    for label, schema in [("全必填 schema", Person), ("可空 schema", PersonNullable)]:
        extractor = model.with_structured_output(schema)
        try:
            result = extractor.invoke(prompt)
            print(f"{label} -> {result}")
        except Exception as exc:
            print(f"{label} 异常: {type(exc).__name__}: {str(exc)[:300]}")
    print("注意：全必填 schema 是否用占位值通过了 Pydantic 校验？")


def case_stream_empty_chunks(model) -> None:
    print("\n=== 用例 3：流式输出中的空 chunk ===")
    chunks = list(model.stream("用一句话解释什么是 AI Agent。"))
    empty = sum(1 for chunk in chunks if not chunk.content)
    non_empty = len(chunks) - empty
    print(f"总 chunk 数: {len(chunks)}, 空 chunk: {empty}, 非空 chunk: {non_empty}")
    text = "".join(str(chunk.content) for chunk in chunks if chunk.content)
    print("过滤空 chunk 后拼接:", text)


def main() -> None:
    model = get_chat_model()
    case_no_history(model)
    case_missing_fields(model)
    case_stream_empty_chunks(model)


if __name__ == "__main__":
    main()
