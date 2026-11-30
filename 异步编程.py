import asyncio



# 异步 async/await
async def fetch_data():
    print('Fetching data...')
    await asyncio.sleep(2)
    print('Data fetched!')
    return {"data": "Sample data"}


res = asyncio.run(fetch_data())
print(res)  # {'data': 'Sample data'}


# 并发执行 asyncio.gather
async def query_user():
    await asyncio.sleep(2)
    return {'user': '张三'}


async def query_order():
    await asyncio.sleep(2)
    return {"order": "订单123"}


async def query_llm():
    await asyncio.sleep(2)
    return {"llm": "LLM回复"}


async def main():
    results = await asyncio.gather(
        query_user(),
        query_order(),
        query_llm()
    )
    print(results)


asyncio.run(main())

#-------------------------------------------

async def generate_tokens():
    tokens = ["你", "好", "，", "世", "界"]

    for token in tokens:
        await asyncio.sleep(1)
        yield token


async def main_streaming():
    async for token in generate_tokens():
        print(token, end=" ", flush=True)


asyncio.run(main_streaming())

# ---------------------------------------------
class AsyncDatabase:
    async def __aenter__(self):
        print('Async enter')
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        print('Async exit')

    async def query(self, sql: str) -> str:
        await asyncio.sleep(2)
        return f"查询结果：{sql}"

async def main():
    async with AsyncDatabase() as db:
        result = await db.query("SELECT * FROM users")
        print(result)

asyncio.run(main())

#---------------------------------
import asyncio
import httpx
async def fetch_url(url: str) -> int:
    async with httpx.AsyncClient() as client:
        response = await client.get(url)   # 异步请求
        return response.status_code

async def main():
    url = 'https://www.baidu.com'
    status_code = await fetch_url(url)
    print(status_code)

asyncio.run(main())

#-----------------------------
from collections.abc import AsyncGenerator

# 异步生成器
async def stream_llm_answers(prompt: str) -> AsyncGenerator[str, None]:
    answers = f"{prompt} 的答案是：AI回答，这是一个流式输出的示例。"
    for char in answers:
        await asyncio.sleep(0.1) # 模拟流式输出的延迟
        yield char

async def main():
    async for char in stream_llm_answers("什么是人工智能？"):
        print(char, end=" ", flush=True)

asyncio.run(main())
#-----------------------------------------------

