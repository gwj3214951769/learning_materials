



# def add(a: int,b: int) -> int:
#     return a+b
#
# print(add(2,3))

from typing import Optional
from pydantic import BaseModel


def get_user_name(user_id: int) -> Optional[str]:  #  Optional[str] 与  str | None 同等
    if user_id == 1:
        return '<NAME>'
    return None

print(get_user_name(1))
print(get_user_name(2))
#------------------------------------

class UserA(BaseModel):
    name: str
    email: str | None


class UserB(BaseModel):
    name: str
    email: str | None = None


print(UserB(name='<NAME>'))


def parse_id(value: str | int) -> str :
    return str(value)


print(parse_id(123))
print(parse_id('456'))

#----------------------------
from typing import Literal
ModelType = Literal['A', 'B', 'C']


def chat(message: str, mode: ModelType) -> str:
    if mode == 'A':
        return f"Mode A: {message}"
    if mode == 'B':
        return f"Mode C: {message}"
    if mode == 'C':
        return f"Mode C: {message}"
    else:
        raise ValueError("Invalid mode")


print(chat('Hello', "A"))  #Mode A: Hello

#------------------------
from enum import Enum

class MessageRole(str, Enum):
    USER = 'user'
    ASSISTANT = 'assistant'
    THINKING = 'thinking'


def creat_message(role: MessageRole, content: str) -> dict[str, str]:
    return {"role": role.value, "content": content}


print(creat_message(MessageRole.USER, "Hello"))  #{'role': 'user', 'content': 'Hello'}
print(MessageRole.USER.value)  # user

#----------------------------------------
from typing import TypedDict


class MessageDict(TypedDict):
    role: str
    content: str


message: MessageDict = {
    "role": "user",
    "content": "Hello",
}
print(message)  # {'role': 'user', 'content': 'Hello'}

"""
from typing import Optional, Union, Any, Callable, Literal, TypeVar

Optional[int]        # int 或 None（= Union[int, None]）
Union[int, str]      # int 或 str（3.10+ 可写 int | str）
Any                  # 任意类型（放弃检查）
Callable[[int, str], bool]   # 接受 (int, str) 返回 bool 的函数
Literal["r", "w"]    # 只能是这几个字面值之一


类型别名（3.12+ 可用 type Point = tuple[float, float] 显式声明别名。）:
UserId = int
Point = tuple[float, float]
Matrix = list[list[float]]

def origin() -> Point:
    return (0.0, 0.0)

# 高级用法:
1.前向引用 / 自引用
# 类引用自己，还没定义完怎么办？用字符串：
@dataclass
class Node:
    value: int
    next: "Node | None" = None     # 用字符串写前向引用
或在文件开头加：
from __future__ import annotations
这样所有注解都变成字符串，无需引号就能写前向引用，还能延迟求值（3.7+ 支持，3.11 起是推荐做法之一）
from __future__ import annotations
@dataclass
class Node:
    value: int
    next: Node | None = None       # 直接写，不用引号
#-------------------
2.泛型（TypeVar + Generic）
from typing import TypeVar, Generic

T = TypeVar("T")

class Box(Generic[T]):
    def __init__(self, value: T) -> None:
        self.value = value

    def get(self) -> T:
        return self.value

Box[int](1).get()       # 类型推断为 int

3.12+ 新语法（PEP 695）：
class Box[T]:
    def __init__(self, value: T) -> None:
        self.value = value
    def get(self) -> T:
        return self.value
#-----------------------------------------
3.Protocol（结构化子类型，鸭子类型的静态版）
from typing import Protocol

class Flyer(Protocol):
    def fly(self) -> None: ...

def take_off(obj: Flyer) -> None:
    obj.fly()

class Bird:
    def fly(self) -> None:
        print("飞")

take_off(Bird())      # 不需要继承，有 fly 方法就行
#-------------------------------------------

4.TypedDict（带类型的 dict）  
from typing import TypedDict

class Movie(TypedDict):
    title: str
    year: int

m: Movie = {"title": "阿凡达", "year": 2009}   
# m["year"] = "2009"                          # 静态检查报错
#-------------------------------------------
5.Annotated（附加元数据）
from typing import Annotated

# pydantic / FastAPI 常用
age: Annotated[int, "must be >= 0"] = 0

# 配合 Field
from pydantic import Field
name: Annotated[str, Field(min_length=1, max_length=50)]
#---------------------------------------------------------
6.Literal 限定值
from typing import Literal

def open_file(mode: Literal["r", "w", "a"]) -> None: ...

open_file("r")      # 
open_file("x")      # 静态检查报错

7.Callable 通常用来标注函数参数、回调函数，以及作为参数传入的函数。
from typing import Callable

def say_hello():
    print("你好！")

def execute(func: Callable):
    func()

execute(say_hello)
func: Callable表示 func预期接收一个可调用对象
Callable 可以指定参数和返回值类型
实际开发中，我们通常不会只写 Callable，而是明确函数的参数和返回值。
Callable[[参数类型1, 参数类型2], 返回值类型]
from typing import Callable

def calculate(
    a: int,
    b: int,
    operation: Callable[[int, int], int],
) -> int:
    return operation(a, b)

def add(a: int, b: int) -> int:
    return a + b

def multiply(a: int, b: int) -> int:
    return a * b

print(calculate(3, 5, add))       # 8
print(calculate(3, 5, multiply))  # 15
"""

#Type hint 是"给工具和人的说明书"，Python 运行时完全不拦你，
# 但 IDE 补全、mypy 静态检查、dataclass 字段识别、FastAPI/pydantic 运行时校验都靠它。
# 现代 Python 的标配是：from __future__ import annotations +
# 小写内置泛型 + X | None + 在 dataclass/pydantic 里把类型当作数据契约。


