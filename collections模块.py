"""
collections.namedtuple 是不可变的、带字段名的元组——本质上还是 tuple，只是每个位置有了名字。它比 dataclass 更轻量、更"元组"，但也更受限。
"""
# print(__doc__)

from collections import namedtuple

Point = namedtuple("Point", ["x", "y"])
p = Point(1, 2)

print(p.x, p.y)    # 1 2        ← 按名访问
print(p[0], p[1])  # 1 2        ← 按位置访问（还是 tuple！）
print(tuple(p))  # (1, 2)
print(len(p))  # 2

"""
创建方式:
from collections import namedtuple

# 字段名用列表
Point = namedtuple("Point", ["x", "y"])

# 字段名用空格/逗号分隔字符串（最常用）
Point = namedtuple("Point", "x y")
Point = namedtuple("Point", "x, y")

# 带默认值（Python 3.7+）
Point = namedtuple("Point", "x y", defaults=[0, 0])
Point()          # Point(x=0, y=0)
Point(1)         # Point(x=1, y=0)

# 带默认值（旧写法，用 _replace / 类属性）
Point.__new__.__defaults__ = (0, 0)
第一个参数 "Point" 是类名，必须和变量名一致（否则 repr 和序列化会不一致）
#------------------------------------------------------
namedtuple 是 tuple 的子类，所以拥有 tuple 的一切：
p = Point(1, 2)

# 可迭代、可解包
x, y = p

# 支持索引、切片
p[0]        # 1
p[::-1]     # (2, 1)

# 可哈希（可作 dict key / 放 set）
d = {p: "点"}
{p, Point(1, 2)}     # {Point(x=1, y=2)}  ← 自动去重

# 可比较大小（按元组顺序）
Point(1, 2) < Point(1, 3)    # True

# 相加、相乘
p + Point(3, 4)              # (1, 2, 3, 4)  ← 结果退化为普通 tuple
p * 2                        # (1, 2, 1, 2)  ← 同上

注意 p + other 返回的是普通 tuple，不再是 Point。
#---------------------------------------------------------
namedtuple 专属方法:
_fields	            字段名元组	                    Point._fields → ('x', 'y')
_replace(**kwargs)	生成新实例（替换部分字段）	        p._replace(x=9) → Point(x=9, y=2)
_asdict()	        转成 dict（3.8+ 返回普通 dict）	p._asdict() → {'x': 1, 'y': 2}
_make(iterable)	    从可迭代对象构造	                Point._make([1, 2])
_field_defaults	    默认值 dict	                    Point._field_defaults

p = Point(1, 2)

p._replace(y=99)          # Point(x=1, y=99)   ← 不可变，返回新实例
p._asdict()               # {'x': 1, 'y': 2}
Point._make([3, 4])       # Point(x=3, y=4)
Point._fields             # ('x', 'y')
#------------------------------------------------
给 namedtuple 加方法
1.继承:
class Point(namedtuple("Point", "x y")):
    __slots__ = ()                 # 防止生成 __dict__，保持轻量

    def distance(self):
        return (self.x ** 2 + self.y ** 2) ** 0.5

Point(3, 4).distance()             # 5.0
__slots__ = () 很关键，否则子类会有 __dict__，失去轻量优势。

2.用 typing.NamedTuple（类型注解版）:
from typing import NamedTuple

class Point(NamedTuple):
    x: int
    y: int = 0

    def distance(self):
        return (self.x ** 2 + self.y ** 2) ** 0.5

Point(3, 4).distance()     # 5.0

typing.NamedTuple 支持类型注解和默认值，是现代推荐写法（相当于带类型的 namedtuple）。
"""
# namedtuple = 不可变、带字段名、可哈希、可解包的轻量元组，适合简单、只读、需当 tuple 处理的数据；
# dataclass = 功能全、可扩展、可变的类，适合有逻辑、需字段控制、要继承的场景。二者互补，
# @dataclass(frozen=True) 正好是中间地带。
