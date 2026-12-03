from enum import Enum

class LLMProviderName(str, Enum):
    OPENAI = "openai"
    DEEPSEEK = "deepseek"
    QWEN = "qwen"
    KIMI = "kimi"
print(LLMProviderName.KIMI, type(LLMProviderName.KIMI))  # LLMProviderName.KIMI <enum 'LLMProviderName'>
print(LLMProviderName.KIMI.value) # kimi
print(LLMProviderName("openai"), type(LLMProviderName("openai"))) # LLMProviderName.OPENAI <enum 'LLMProviderName'>

# {{ 和 }} 在字符串格式化时会各变成一个 { 和 }。这是 str.format() 和 f-string 共用的"转义花括号"规则。
print("{{}}".format())        # {}
print("{{aa}}".format())      # {aa}
print("{{{}}}".format("x"))   # {x}      ← {{ → {，{} → x，}} → }
print("{{{name}}}".format(name="Tom"))  # {Tom}
print("{0[name]}".format({"name": "Jack"}))  # Jack


# enumerate 是 Python 内置函数，用来在遍历可迭代对象时，同时获得“序号”和“元素”。start默认为0
# enumerate 返回的是迭代器，只能遍历一次
e = enumerate(["a", "b"])
print(list(e))  # [(0, 'a'), (1, 'b')]
print(list(e))  # []

# 字典默认遍历键
d = {"a": 1, "b": 2}
for i, key in enumerate(d, start=1):
    print(i, key, d[key])
"""
1 a 1
2 b 2
"""

# Path.glob() 是 pathlib.Path 对象的方法，用来在当前路径下按通配符模式查找文件和目录，返回一个生成器。
# Path.read_text(encoding=None, errors=None) pathlib.Path 对象的方法，用来一次性读取整个文本文件并返回字符串
# encoding：编码，默认 None，表示用系统默认编码（跨平台时建议显式写 "utf-8"）
# errors：错误处理方式，如 "ignore"、"replace"，默认 None（等同 "strict"，遇到解码错误就抛异常）
# 返回值：str
from pathlib import Path
g = Path(".").glob("*.py")
print(list(g))  # 第一次：有内容
print(list(g))  # 第二次：[]

p = Path("data/report.csv")

print(p.name)   # report.csv   完整文件名（含后缀）
print(p.stem)    # report       文件名去掉最后一个后缀
print(p.suffix)   # .csv         最后一个后缀
print(p.suffixes)  # ['.csv']       所有后缀列表


# Python 3.8 引入：/ 之前的参数只能按位置传，不能按关键字传。
def f(a, b, /, c, d, *, e):
    """
    / 左边 = 纯位置参数
    * 右边 = 纯关键字参数
    a, b 在 / 左边 → 只能位置传，写 f(a=1) 会报 TypeError
    c, d 在 / 和 * 之间 → 位置、关键字都行
    e 在 * 右边 → 只能关键字传
    """
    ...