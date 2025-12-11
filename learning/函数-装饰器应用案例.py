import functools
import time


# v1 = time.time()
# print(v1)   # 1741446322.6172593   从1970年1月1日00:00:00起至现在的秒数

# 函数执行时间
# def timer(func):
#     def inner(*args, **kwargs):
#         start = time.time()
#         res = func(*args, **kwargs)
#         end = time.time()
#         print(f'耗时：{end - start}')
#         return res
#     return inner
# @timer # do_something = timer(do_something)
# def do_something():
#     result = 0
#     for i in range(1000000):
#         result += i
#     return result
#
# do_something()  # 耗时：0.06665301322937012
# data = do_something()
# print(data)


def counter(func):
    @functools.wraps(func)   # 保留func的元信息  如 func.__name__ 等
    def inner(*args, **kwargs):
        result = []
        for i in range(5):
            res = func(*args, **kwargs)
            result.append(res)

        return result

    return inner

@counter
def do_something():
    result = 0
    for i in range(1000000):
        result = result + i
    return result


data = do_something()
print(data)  # [499999500000, 499999500000, 499999500000, 499999500000, 499999500000]
print(do_something.__name__)  # inner

do_something = counter(do_something)
print(do_something.__name__)  # inner
