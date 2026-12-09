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

"""
Counter 是 Python 标准库 collections 模块中的一个字典子类，
专门用于计数（统计可哈希对象出现的次数）。它的本质是 {元素: 出现次数} 的字典，但提供了很多便捷方法。

from collections import Counter

# 方式一：从可迭代对象（最常见）
c1 = Counter(['a', 'b', 'a', 'c', 'a', 'b'])
# Counter({'a': 3, 'b': 2, 'c': 1})

c2 = Counter("hello")
# Counter({'l': 2, 'h': 1, 'e': 1, 'o': 1})

# 方式二：从字典
c3 = Counter({'a': 3, 'b': 2})
# Counter({'a': 3, 'b': 2})

# 方式三：关键字参数
c4 = Counter(a=3, b=2, c=1)
# Counter({'a': 3, 'b': 2, 'c': 1})

# 方式四：空 Counter
c5 = Counter()

c = Counter("banana")
# Counter({'a': 3, 'n': 2, 'b': 1})

c['a']           # 3
c['z']           # 0  ← 注意：不存在的键返回 0，不会报错（关键特性）

most_common([n]) —— 最常见的 n 个元素
c.most_common(2)   # [('a', 3), ('n', 2)]
c.most_common()    # 全部，按次数降序

# 更新计数
c = Counter()
c.update("aab")        # 从可迭代对象添加
c.update({'c': 3})     # 从字典添加
c.update(d=2)          # 关键字
# Counter({'c': 3, 'a': 2, 'b': 1, 'd': 2})
c.subtract("a")        # Counter({'c': 3, 'd': 2, 'a': 1, 'b': 1}) 减去计数（允许变负数，但不会删除键）

# elements() —— 按计数展开为迭代器
c = Counter(a=2, b=1)
list(c)              # ['a', 'b', 'c', 'd']   字典子类 ->  list(dict) -> [key1,key2,key3,...]
list(c.elements())     # ['a', 'a', 'b']

# total() —— 所有计数之和（Python 3.10+）
Counter(a=2, b=3).total()   # 5

# clear()、copy()、del
c.clear()           # 清空
del c['a']          # 删除某个键（与普通 dict 一样）

# 运算（Counter 支持集合式运算）
a = Counter(x=3, y=1)
b = Counter(x=1, z=2)

a + b     # Counter({'x': 4, 'z': 2, 'y': 1})  计数相加
a - b     # Counter({'x': 2, 'y': 1})           计数相减（丢弃 ≤0）
a & b     # Counter({'x': 1})                   取最小（交集）
a | b     # Counter({'x': 3, 'z': 2, 'y': 1})   取最大（并集）

# 也支持一元运算
+c        # 去掉 ≤0 的项 返回一个新 Counter，原对象不变。
-c        # 对每个元素的计数取负，然后丢弃取负后 ≤ 0 的项（即只保留原计数 < 0 的项，并翻成正数）。返回一个新 Counter，原对象不变。
注意：+、- 运算会丢弃计数 ≤ 0 的元素；如需保留，用 subtract()
"""
from collections import Counter
c = Counter()
c.update("aab")        # 从可迭代对象添加
c.update({'c': 3})     # 从字典添加
c.update(d=2)          # 关键字
print(c.most_common())
c.subtract("a")
print(dict(c), type(c))
print(+c)