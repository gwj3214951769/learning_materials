import itertools

# v1 = [1, 2, 3]
# v2 = [82, 19]
# v = itertools.chain(v1,v2)
# print(v)  # <itertools.chain object at 0x0000024F371A9360>
# for item in v:
#     print(item)
# 1
# 2
# 3
# 82
# 19
#______________________________________________

import functools

from flask import ctx


# 偏函数
# def func(a1, a2):
#     print(a1, a2)
#
# new_func = functools.partial(func, 123)
# new_func(2)
# 123 2
#________________________________________

class LocalProxy(object):
    def __init__(self, xxx):
        self.xxx = xxx()  # ctx.session

    def __setitem__(self, key, value):
        self.xxx[key] = value   # ctx.session[key] = value

    def __getitem__(self, item):
        return self.xxx[item]  # ctx.session[item]

    def __getattr__(self, item):
        return getattr(self.xxx, item)   # ctx.request.method


def func():
    return ctx.session


x1 = LocalProxy(func())
x1['k1'] = 123
x1['k8']


def function():
    return ctx.request

x2 = LocalProxy(function)
print(x2.method)
