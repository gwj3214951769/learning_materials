import asyncio


# l = [1,2,3,4,5,6,7,8,9]
# async def prt():
#     for i in l:
#         print(i, end=" ")
#         await asyncio.sleep(1)
#
# asyncio.run(prt())
#
# class Bnm:
#     qwe: str
#
# class Coo(Bnm):
#     qwe: str = "1"
#
# print("\n\n" + Coo.qwe) #  1
# print(Bnm.qwe) # type object 'Bnm' has no attribute 'qwe'

from enum import Enum
class LLMProviderName(str, Enum):
    OPENAI = "openai"
    DEEPSEEK = "deepseek"
    QWEN = "qwen"

print(LLMProviderName("openai"))  # LLMProviderName.OPENAI