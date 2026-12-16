"""
@dataclass 是 Python 3.7+ 引入的装饰器，自动为类生成 __init__、__repr__、__eq__ 等方法，减少样板代码。
"""
from dataclasses import dataclass

@dataclass
class Point:
    x: int
    y: int

p = Point(1, 2)
print(p)            # Point(x=1, y=2)
print(p == Point(1, 2))  # True



# 有默认值的字段必须放在无默认值字段之后，否则会报错
@dataclass
class User:
    name: str
    age: int = 18
    active: bool = True

# 可变默认值：用 field(default_factory=...)
from dataclasses import dataclass, field

@dataclass
class Team:
    name: str
    members: list = field(default_factory=list)

# field() 的常用参数
"""
field(
    default=...,              # 默认值
    default_factory=...,      # 工厂函数产生默认值（可变类型）
    init=True,                # 是否出现在 __init__ 参数中
    repr=True,                # 是否出现在 __repr__ 中
    compare=True,             # 是否参与 == 比较
    hash=None,                # 是否参与 hash
    metadata=None,            # 附加元数据
)
"""

# @dataclass 装饰器参数
# 让一个"可变的 dataclass"也能生成 __hash__，从而可以放进 set / 作 dict 的 key。
# unsafe_hash=True "unsafe"（不安全）是因为 dataclass 没法阻止你事后修改字段，一旦改了参与 hash 的字段，对象在 dict/set 里就"消失"了。
# kw_only=False 是 默认值，表示字段既能按位置、也能按关键字传参（传统行为）。
# 把它改成 kw_only=True（Python 3.10+）后，该类所有字段只能用关键字传参，位置传参会报错
@dataclass(
    init=True,       # 生成 __init__
    repr=True,       # 生成 __repr__
    eq=True,         # 生成 __eq__
    order=False,     # 生成 <, <=, >, >=    支持比较排序
    unsafe_hash=False,
    frozen=False,    # 不可变（类似 namedtuple） （可哈希，可作 dict key）
    slots=False,     # Python 3.10+，节省内存
    kw_only=False,   # Python 3.10+，强制关键字参数
)
class Foo:
    ...

# __post_init__：初始化后处理
@dataclass
class Rectangle:
    width: float
    height: float
    area: float = field(init=False)   # 不通过 __init__ 传入

    def __post_init__(self):
        self.area = self.width * self.height

r = Rectangle(2, 3)
print(r.area)   # 6


# 继承
@dataclass
class Animal:
    name: str
    age: int = 0

@dataclass
class Dog(Animal):
    breed: str = "unknown"

Dog("旺财", 3, "柴犬")


# 继承时若父类字段带默认值、子类字段不带默认值，会报错；解决办法是用 kw_only=True（3.10+）
# 有默认值的字段必须放在无默认值字段之后  kw_only=True 是唯一能优雅绕过它的方式（都是关键字参数传参不影响顺序）
@dataclass(kw_only=True)
class Dog(Animal):
    breed: str



from dataclasses import dataclass, field, asdict, astuple

@dataclass
class Employee:
    name: str
    salary: float
    skills: list[str] = field(default_factory=list)

    def __post_init__(self):
        if self.salary < 0:
            raise ValueError("salary must be >= 0")

e = Employee("张三", 8000, ["Python", "SQL"])

# 转成字典 / 元组
print(asdict(e))    # {'name': '张三', 'salary': 8000, 'skills': ['Python', 'SQL']}
print(astuple(e))   # ('张三', 8000, ['Python', 'SQL'])

# 用元组或字典构造
e2 = Employee(*astuple(e))
