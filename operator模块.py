# operator 是 Python 标准库模块，把各种运算符（+、[]、. 等）封装成普通函数，方便当参数传递、组合、排序。
"""函数	                    等价写法	                    用途
itemgetter("k")	            lambda x: x["k"]	        取字典键 / 序列下标
itemgetter(0, 2)	        lambda x: (x[0], x[2])	    多键
attrgetter("a.b")	        lambda x: x.a.b	            取嵌套属性
methodcaller("strip")	    lambda x: x.strip()	        调用方法
add / sub / mul / truediv	lambda a, b: a + b	        代替运算 lambda
contains(a, b)	            b in a
not_ / truth / is_	        not x / bool(x) / is
"""
import operator

print(operator.add(1, 2))  #  等价于 1 + 2，返回 3
print(operator.mul(3, 4))  # 等价于 3 * 4，返回 12
print(operator.eq(1, 1))  # 等价于 1 == 1，返回 True
print(operator.lt(1, 2))   # 等价于 1 < 2，返回 True



from functools import reduce    # reduce 的作用是：对一个可迭代对象中的元素做“累积运算”。
# reduce(function, iterable[, initializer])
# reduce(function, iterable)
# reduce(function, iterable, initializer)
# iterable 是必填的；initializer 是可选的，写了就用它作为初始值，不写就用可迭代对象的第一个元素作为初始值。
nums = [1, 2, 3, 4]
print(reduce(operator.add, nums))  # 10，等价于累加
print(reduce(operator.add, nums, 100))  # 110   (((100 + 1) + 2) + 3) + 4


data = [("apple", 3), ("banana", 1), ("orange", 2)]
data.sort(key=operator.itemgetter(1))   # operator.itemgetter(1) 表示取每个元素的第 2 项作为排序依据
print(data)  # [('banana', 1), ('orange', 2), ('apple', 3)]