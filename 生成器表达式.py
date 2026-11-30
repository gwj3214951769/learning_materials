g = (x * 2 for x in range(3))  # 生成器表达式  当生成器表达式是某个函数调用的唯一实参时，外层括号可以和函数调用的括号合并，看起来“省掉了”：
print(x * 2 for x in range(3))  # <generator object <genexpr> at 0x0000019BF27D1E00>
print((x * 2 for x in range(3)), 9)  # <generator object <genexpr> at 0x0000028BFFC01E00> 9
print(g)  # <generator object <genexpr> at 0x0000016C5B520510>
print(iter(g) is g) # True
print(type(g))   # <class 'generator'>
print(next(g))   # 0
print(next(g))   # 2
print(next(g))   # 4
print(next(g))   # StopIteration
"""
StopIteration 是 Python 内置异常，表示迭代器已经耗尽，没有更多元素了。
它是迭代协议的一部分，for 循环、next()、生成器都依赖它来判断“结束”。
for 循环内部会捕获 StopIteration 并静默结束循环，所以你平时看不到它
手动 next() 时才需要自己处理
"""
# g = [x * 2 for x in range(3)]
# print(type(g))  # <class 'list'>
# it = iter([1, 2])  # iter() 是 Python 内置函数，负责把可迭代对象转换成迭代器
# print(next(it))  # 1
# print(next(it))  # 2
# print(type(it))   # <class 'list_iterator'>
# print(iter(it) is it)   # True，迭代器对自己调 iter 返回自身
#
# k = iter([1, 2, 3])   # 迭代器只能消费一次
# print(list(k))   # [1, 2, 3]
# print(list(k))   # []
#---------------------------------------------
# 元组的构造靠的是逗号，不是括号   空()是唯一的例外——没有逗号也能构造元组，因为这是空元组的专用字面量。
x = 4, 5, 6, 7, 8
print(x, type(x)) # (4, 5, 6, 7, 8) <class 'tuple'>
y = "w",
print(y, type(y))  # ('w',) <class 'tuple'>
z = ()
print(z, type(z)) # () <class 'tuple'>
