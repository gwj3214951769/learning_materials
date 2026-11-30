import asyncio
import concurrent
import time
from typing import Any
from pydantic import BaseModel, Field

class AgentRequest(BaseModel):
    user_id: str = Field(..., description="用户ID")
    order_id: str = Field(..., description="订单ID")
    question: str = Field(..., description="用户问题")

async def query_user(user_id: str) -> dict[str, Any]:
    print("开始查询用户信息")
    await asyncio.sleep(1)
    print("查询用户信息完成")
    return {"user_id": user_id, "name": "张三", "age": 30}

async def query_order(order_id: str) -> dict[str, Any]:
    print("开始查询订单信息")
    await asyncio.sleep(1)
    print("查询订单信息完成")
    return {"order_id": order_id, "user_id": "123", "status": "paid"}

async def query_logistics(order_id: str) -> dict[str, Any]:
    print("开始查询物流信息")
    await asyncio.sleep(5)
    print("查询物流信息完成")
    return {"order_id": order_id, "status": "shipped", "company": "顺丰", "eta": "1天"}

async def call_llm(
        question: str,
        user: dict[str, Any],
        order: dict[str, Any],
        logistics: dict[str, Any],
) -> str:
    print("开始调用LLM")
    await asyncio.sleep(1)
    print("调用LLM完成")
    return {
        f"用户{user['name']}，订单{order['order_id']}，物流{logistics['company']}，问题{question}"
    }

# 增加安全的函数
async def safe_call_tool(
        tool_name: str,
        coro,
        timeout: float = 2,
):
    try:
        return await asyncio.wait_for(coro , timeout)  # 设置超时
    except asyncio.TimeoutError:
        return{
            "error": f"调用{tool_name}超时",
            "timeout": timeout,
        }
    except Exception as e:
        return {
            "error": f"调用{tool_name}失败：{e}",
        }

async def agent_run(request: AgentRequest) -> str:
    print("开始处理请求")
    user, order, logistics = await asyncio.gather(
        safe_call_tool("query_user",query_user(request.user_id)),
        safe_call_tool("query_order",query_order(request.order_id)),
        safe_call_tool("query_logistics",query_logistics(request.order_id)),
    )
    if "error" in logistics:
        return f"查询物流信息失败：{logistics['error']}"
    if "error" in order:
        return f"查询订单信息失败：{order['error']}"
    if "error" in user:
        return f"查询用户信息失败：{user['error']}"


    answer = await call_llm(
        question=request.question,
        user=user,
        order=order,
        logistics=logistics,
    )

    print("处理请求完成")
    return answer

async def main():
    start = time.perf_counter()
    request = AgentRequest(
        user_id="123",
        order_id="456",
        question="我的订单状态是多少？"
    )
    answer = await agent_run(request)
    end = time.perf_counter()
    print(answer)
    print(f"总耗时：{end-start:.2f}秒")

asyncio.run(main())






