import asyncio
from pydantic import BaseModel


class ChatRequest(BaseModel):
    message: str
    model: str = "gpt-3.5-turbo"
    temperature: float = 0.7


class ChatResponse(BaseModel):
    model: str
    answer: str


async def call_llm(message: str, model: str="gpt-3.5-turbo", temperature: float=0.7) -> str:
    print("正在调用LLM模型...")
    print(f"模型：{model},温度{temperature}")
    print(f"用户消息：{message}")
    await asyncio.sleep(1)

    return f"LLM回复：{message}"


async def chat(request: ChatRequest) -> ChatResponse:
    answer = await call_llm(request.message, request.model, request.temperature)
    return ChatResponse(model=request.model, answer=answer)


async def main():

    requests = ChatRequest(message="你好，世界", model="gpt-3.5-turbo", temperature=0.7)
    response = await chat(requests)
    print(response.model_dump())

asyncio.run(main())