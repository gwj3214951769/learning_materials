# 创建简单的函数（一行表示+内置return）

# def f1(a1):
#     return a1 + 100
# ret = f1(100)
# print(ret)  # 200

# f1 = lambda a1: a1+100
# ret = f1(100)
# print(ret)  # 200

# 匿名函数
# def f1():
#     return 100
# def f2():
#     return 200
# func_list = [f1, f2]
# print(func_list)  # [<function f1 at 0x000002582DAD3E20>, <function f2 at 0x000002582DECCA60>]
# func_list = [lambda : 100,  lambda : 200]
# print(func_list)  # [<function <lambda> at 0x000001CE9A3C2200>, <function <lambda> at 0x000001CE9A3C2320>]

# 对字符进行切割并获取局部数据，定义函数接收参数，处理获得到的后缀名并返回。
# def func(data_str):
# 	return data_str.split(".")[-1]
# name = "01 Python基础入门.mp4"
# ext = func(name)
# print(ext)  # mp4

# func = lambda data_str:data_str.split(".")[-1]
# name = "01 Python基础入门.mp4"
# ext = func(name)
# print(ext)  # mp4

# 函数当做参数进行传递
# data_list = [
#     '5 编译器和解释器.mp4',
#     '9 Python解释器种类.mp4',
#     '2 课堂笔记的创建.mp4',
#     '8 Python介绍.mp4',
#     '7 编程语言的分类.mp4',
#     '3 常见计算机基本概念.mp4',
#     '1 今日概要.mp4',
#     '6 学习编程本质上的三件事.mp4',
#     '4 编程语言.mp4',
# ]
# ret = sorted(data_list,key=lambda x:int(x.split(" ")[0]) )
# print(ret)  # ['1 今日概要.mp4', '2 课堂笔记的创建.mp4', '3 常见计算机基本概念.mp4', '4 编程语言.mp4', '5 编译器和解释器.mp4', '6 学习编程本质上的三件事.mp4', '7 编程语言的分类.mp4', '8 Python介绍.mp4', '9 Python解释器种类.mp4']

# lambda表达式本质是函数 + 未执行则内部代码不会调用
# func_list = [lambda :1, lambda :2, lambda :3]
# ret = func_list[0]()
# print(ret)            # 1
# ret = func_list[1]()
# print(ret)            # 2
# ret = func_list[2]()
# print(ret)            # 3


# size = 19
# func_list = [lambda: 1 + size, lambda: 2 + size, lambda: 3 + size]
# ret = func_list[1]()
# print(ret)  # 21

# size = 19
# func_list = [lambda: 1 + size, lambda: 2 + size, lambda: 3 + size]
# size = 20
# ret = func_list[1]()
# print(ret)  # 22

# size = 19
# func_list = [lambda: 1 + size, lambda: 2 + size, lambda: 3 + size]
# ret = func_list[1]()
# print(ret)  # 21
# size = 20
# ret = func_list[1]()
# print(ret)  # 22


# lambda表达式本质是函数 + 未执行则内部代码不会调用 + 参数
# size = 10
# func_list = [lambda x: x + 1 + size, lambda x: x + 2 + size, lambda x: x + 3 + size]
# ret = func_list[0](100)
# print(ret)  # 111

# lambda表达式本质是函数 + 未执行则内部代码不会调用  + 推导式
# func_list = [lambda: 666 for i in range(10)]
# ret = func_list[0]()
# print(ret)    # 666
# ret = func_list[1]()
# print(ret)   # 666

# size = 2
# func_list = [lambda: 666 + size for i in range(10)]
# ret = func_list[0]()
# print(ret)  # 668

# func_list = [lambda: 100 + i for i in range(10)]
# ret = func_list[0]()
# print(ret)   # 109
# ret = func_list[9]()
# print(ret)   # 109

x = lambda m=1: m + 1
print(x())  # 2
print(x(2))  # 3
