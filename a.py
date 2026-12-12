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


# 枚举成员是“实例”，不是“类型”
# 枚举在创建成员时会自动给每个实例挂上 .value（定义时等号右边的值）
# 调用枚举类时，必须传一个参数，要么是值，要么用 [] 传名
from enum import Enum
class LLMProviderName(str, Enum):
    OPENAI = "openai"
    DEEPSEEK = "deepseek"
    QWEN = "qwen"

print(LLMProviderName("openai"))   # LLMProviderName.OPENAI
print(LLMProviderName["DEEPSEEK"])  # LLMProviderName.DEEPSEEK
print(LLMProviderName["QWEN"].name ,LLMProviderName["QWEN"].value)  # QWEN qwen
print(LLMProviderName.OPENAI, LLMProviderName.OPENAI.name, LLMProviderName.OPENAI.value)  # LLMProviderName.OPENAI OPENAI openai
for provider in LLMProviderName:
    print(provider)

from enum import Flag, auto
# auto() 自动分配2 的幂（1、2、4、8…），保证每个成员占一个独立的 bit，这是 Flag 正确工作的前提。
# Flag 不允许成员值重复（不像 Enum 的别名）  Flag 默认禁止别名，因为别名在位运算里没有意义。
class Perm(Flag):
    NONE    = 0        # 空标志，通常显式定义
    READ    = auto()   # 1
    WRITE   = auto()   # 2
    EXECUTE = auto()   # 4

p = Perm.READ | Perm.WRITE  # 组合 组合标志、添加标志
print(p, p.name, p.value) # Perm.WRITE|READ None 3  （Python 版本 ≤ 3.10 .name -> None ； 3.11+ -> READ|WRITE
print(p & Perm.READ, p & Perm.EXECUTE )  # Perm.READ Perm.NONE  判断包含
print(Perm.READ in p)  # True 判断包含
print(~Perm.WRITE)  # Perm.EXECUTE|READ  所有已定义成员去掉 WRITE
print(Perm(3))  # Perm.WRITE|READ
print(Perm(0))  # Perm.NONE
print(Perm(6))  # Perm.EXECUTE|WRITE
print(Perm(7))  # Perm.EXECUTE|WRITE|READ
p &= ~Perm.WRITE             # 移除 WRITE   p = Perm.WRITE|READ & Perm.EXECUTE|READ
print(p)   # Perm.READ
p ^= Perm.EXECUTE     #  # 切换 EXECUTE  切换标志（有则删、无则加）
print(p)   # Perm.EXECUTE|READ
p ^= Perm.EXECUTE
print(p)  # Perm.READ
print("-"*20)
print(Perm.EXECUTE, Perm.EXECUTE.name, Perm.EXECUTE.value)  # Perm.EXECUTE EXECUTE 4
for m in Perm:               # 只遍历单 bit 成员，不含组合值
    print(m.name, m.value)
