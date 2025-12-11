# 1.生成器函数（函数中出现了yield关键字）
# 在生成器函数中，return语句的值并不会直接返回给调用者。生成器函数结束时会抛出一个StopIteration异常，
# 而return语句的值会被封装在这个异常的value属性中。要获取这个返回值，外部代码需要捕获这个异常并访问其value属性。
def info():
    v1 = 100
    yield v1 + 10
    v2 = 200
    yield v2 + 10

    return v1 + v2
# 2.执行生成器函数，不会执行函数内部的代码，而是直接返回一个生成器对象
ret = info()
print(ret)   # <generator object info at 0x0000024A290B46D0>  -> 生成器对象

# 3.通过next+生成器对象，执行函数中的代码
# 执行函数到第一个yield
# value = next(ret)
# print(value)   # 110
#
# # 接着到第二个yield
# value = next(ret)
# print(value)   # 210

# value = next(ret)  # 执行完毕后，报错StopIteration: 300
# print(value)
# try:
#     value = next(ret)
#     print(value)
# except StopIteration as e:
#     print(e.value)  # 300

# 避免报错
# for item in ret:
#     print(item)
# 110
# 210

# def my_range(limit):
#     i = 0
#     while i < limit:
#         yield i
#         i = i + 1
# ret = my_range(20)
# for item in ret:
#     print(item)

