# 结构化输出：Schema 管形状，不管真实性

日期：2026-12-23

## 结论
`with_structured_output(PydanticModel)` 返回的是经过 Pydantic 校验的对象，但 Pydantic 只校验**类型与结构**，不校验**内容是否来自原文**。字段是 `int` 时，模型填 `-1`、`0` 都能通过校验。

## 关键观察
- 全必填 schema + 原文缺失字段：模型用 `age=0`、`city=''`（或 `-1`、`未提及`）等占位值满足 schema，不抛异常。
- 可空 schema（`int | None = Field(default=None, description="原文未提及则填 null，禁止猜测")`）：模型返回 `None`。

## 应对手段（由弱到强）
1. Schema 表达未知：字段可空 + 描述里明确“未提及填 null，禁止猜测”
2. 字段约束（`ge`/`le`/`Literal`/正则）过滤明显非法值
3. 应用层 grounding 校验：回原文匹配或二次核验
4. 关键字段要求返回原文片段/引用，找不到判为未知
5. 高风险场景人工确认

## 常见误区
- “换 Pydantic 或 `strict=True` 就能防幻觉”：不能。`strict=True` 只防类型强转（如 `"29"` → `29` 这类隐式转换），不防语义编造。
- 模型服务侧 JSON Schema strict / constrained decoding 也只保证输出符合 schema，不保证值真实。
- 行为依赖模型能力与接入方式：指令遵循弱的模型可能无视“未提及填 null”，不同服务对可空字段和 structured output 的支持也不同，需在目标模型上实测。

## 心智模型
Schema 管「形状」，模型能力决定「配合度」，应用层校验才能管「真实性」。
