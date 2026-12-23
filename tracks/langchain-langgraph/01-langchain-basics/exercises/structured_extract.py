from pydantic import BaseModel, Field

from shared.llm import get_chat_model

TEXT = "林晓今年 29 岁，住在杭州，擅长 Python 和数据处理。"


class Person(BaseModel):
    name: str = Field(description="姓名")
    age: int = Field(description="年龄")
    city: str = Field(description="所在城市")
    skills: list[str] = Field(description="技能列表")


def main() -> None:
    model = get_chat_model()
    extractor = model.with_structured_output(Person)

    result = extractor.invoke(f"从这段文本中抽取人物信息：{TEXT}")
    print("type:", type(result).__name__)
    print("result:", result)
    print("json:", result.model_dump_json())


if __name__ == "__main__":
    main()
