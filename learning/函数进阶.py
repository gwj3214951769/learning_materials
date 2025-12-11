# def f1(v1, v2):
#     print(v1 + v2)
#
# f1(11, 22)  # 33
# f1(11, v2=22)  # 33
#
# f1(*[11, 22])  # 33
# f1(**{'v1':11, 'v2':22})   #  33


# def f3(*args, **kwargs):
#     print(args, kwargs)
#     print(*args)

# f3(11, 22, 33)  # (11, 22, 33) {}
# f3(v1=123, v2=456)   # () {'v1': 123, 'v2': 456}
# f3(11, 22, 44, v1=123, v2=456)  # (11, 22, 44) {'v1': 123, 'v2': 456}
# f3(*[11, 22])  # (11, 22) {}
# f3(**{'v1':88, 'v2':99})    # () {'v1': 88, 'v2': 99}
# f3(*(12, 90),**{'v1':88, 'v2':99})  # (12, 90) {'v1': 88, 'v2': 99}

# print(*[1,2,3,4,5,6,7,8,9]) # 1 2 3 4 5 6 7 8 9

# def f1(v1,v2=[]):
#     v2.append(v1)
#     print(v2)
#
# f1(1)  # [1]
# f1(2,[88,99])  # [88, 99, 2]
# f1(3)   # [1, 3]
# f1(8)   # [1, 3, 8]


# def f1(v1, v2=None):
#     if v2 == None:
#         v2 = []
#         print(v1, v2)
#
# f1(1)
# f1(2)
# f1(3)


# def func(v1):
#     v1.append(999)
#     print(v1)
#
# name = [11, 22]
# func(name)  # [11, 22, 999]
# print(name) # [11, 22, 999]


# name = "中国联通"
# salary = 10000
# if True:
#     email = "xxx@unicom.com"
#
# for i in range(10):
#     pass
#
# print(name,salary,email,i)   # 中国联通 10000 xxx@unicom.com 9


# 内部没有可以往上级找
# name = "中国联通"
# salary = 10000
# if True:
#     email = "xxx@unicom.com"
#
# for i in range(10):
#     pass
#
# def func(a1,a2):
#     a3 = a1 + a2 + salary
#     print(a3)
#
# func(11,22)  # 10033


# name = "中国联通"
# salary = 10000
# if True:
#     email = "xxx@unicom.com"
#
# for i in range(10):
#     pass
#
# def func(a1,a2):
#     salary = 100
#     a3 = a1 + a2 + salary
#     print(a3)
#
# func(11,22)  # 133
# print(salary)  # 10000


# 全局变量
# NAME = "中国来南通"
# SALARY = 10000
# def func(a1, a2):
#     # 局部变量
#     global SALARY
#     SALARY = 200
#     a3 = a1 + a2 + SALARY
#     print(a3)
#
# func(11, 22)   # 233
# print(SALARY)    # 200


# 全局变量
# NAME = "中国来南通"
# ROLE = [11,22]
# def func(a1,a2):
#     # 局部变量
#     ROLE.append(100)
#     a3 = a1 + a2 + ROLE
#     print(a3)
#
# func([1,2],[3,4])  # [1, 2, 3, 4, 11, 22, 100]
# print(ROLE)  # [11, 22, 100]


# 一般情况下，global用于进行重新赋值。
# 全局变量
# NAME = "中国来南通"
# ROLE = [11, 22]
# def func(a1, a2):
#     # 局部变量
#     global ROLE
#     ROLE = 999
#     a3 = a1 + a2 + ROLE
#     print(a3)
#
# func(1, 1)  # 1001
# print(ROLE)  # 999

# 函数-嵌套
# city = "青海"
# def func(a1):
#     a2 = a1 + 100
#
#     def f1():
#         name = "ROOT"
#         print(name)
#
#     def f2():
#         size = 100
#         print(size)
#
#     f1()  # ROOT
#
#     f2()  # 100
#     print(a2)
#
# func(100)  # 200

# def func(a1):
#
#     def f1():
#         return a1 + 100
#     return f1
# v1 = func(10)    # 函数
# v2 = func(20)    # 函数
# v3 = func(30)     # 函数
# print(v1, v2, v3)  # <function func.<locals>.f1 at 0x0000015FF7FF0A60> <function func.<locals>.f1 at 0x0000015FFFA82200> <function func.<locals>.f1 at 0x0000015FFFA82320>
# print(v1(), v2(), v3())  # 110 120 130


# def send_email(to, subject, content):
#     print(123)
#     ...
#
# send_email("wupeiqi@live.com", "发工资", "本月工资100000")
# send_email("zhangkai@live.com", "发工资", "本月工资100000")
# send_email("eric@live.com", "发工资", "本月工资100000")


# def send_email(to, subject, content):
#     print("发邮件：", to, subject, content)
#
# def outer(func):
#     def inner(to, subject, content):
#         print(123)
#         func(to, subject, content)
#     return inner
#
# v1 = outer(send_email)  # v1是inner函数；闭包：func=send_email函数
# v1("wupeiqi@live.com", "发工资", "本月工资100000")
# v1("zhangkai@live.com","发工资","本月工资100000")
# v1("eric@live.com","发工资","本月工资100000")

# 绕了一圈，本质上还是发送邮件
# 优势：没有改变原来的函数定义+函数执行方法，让你的原来的执行前自定义写操作
# 劣势：代码量增加


# def outer(func):
#     def inner(to, subject, content):
#         print(123)
#         func(to, subject, content)
#         print(666)
#
#     return inner
#
# @outer   # send_email = outer(send_email)
# def send_email(to, subject, content):
#     print("发邮件：", to, subject, content)
#
#
# # 原来的代码：调用方法
# send_email("wupeiqi@live.com", "发工资", "本月工资100000")
# send_email("zhangkai@live.com", "发工资", "本月工资100000")
# send_email("eric@live.com", "发工资", "本月工资100000")


# 参数
# def outer(func):
#     def inner(*args, **kwargs):
#         print(123)
#         func(*args, **kwargs)
#         print(456)
#     return inner
#
#
# @outer  # send_email = outer(send_email)    inner
# def send_email(to, subject, content):
#     print("发邮件：", to, subject, content)
#
#
# @outer  # send_wechat = outer(send_wechat)  inner
# def send_wechat(to, content):
#     print("发送微信", to, content)
#
#
# # 原来的代码：调用方法
# send_email("wupeiqi@live.com", "发工资", "本月工资100000")
# send_email("zhangkai@live.com", "发工资", "本月工资100000")
# send_email("eric@live.com", "发工资", "本月工资100000")
#
# send_wechat("eric@live.com", "本月工资100000")
# send_wechat("zhangkai@live.com", "本月工资100000")
# send_wechat("wupeiqi@live.com", "本月工资100000")


# 返回值
# def outer(func):
#     def inner(*args, **kwargs):
#         print(123)
#         res = func(*args, **kwargs)
#         return res    # 返回原函数的返回值
#
#     return inner
#
#
# @outer   # send_email = outer(send_email)    inner
# def send_email(to, subject, content):
#     # print("发邮件：", to, subject, content)
#     return "成功1"
#
#
# @outer
# def send_wechat(to, content):
#     # print("发送微信", to, content)
#     return "成功2"
#
#
# # 原来的代码：调用方法
# v1 = send_email("wupeiqi@live.com", "发工资", "本月工资100000")
# print(v1)
#
# v2 = send_wechat("eric@live.com", "本月工资100000")
# print(v2)


def akk(a, b):
    ...
akk(1, 2)

# data = {'x': 10, 'y': 20}
# tem = {**data}   # 这实际上没有太多用处，因为它只是复制了data
# print(tem)  # {'x': 10, 'y': 20}


