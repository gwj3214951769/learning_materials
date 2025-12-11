# class IterRange(object):
#     def __init__(self, num):
#         self.num = num
#         self.counter = -1
#
#     def __iter__(self):
#         return self
#
#     def __next__(self):
#         self.counter += 1
#         if self.counter == self.num:
#             raise StopIteration()
#         return self.counter
#
# class XRange(object):
#     def __init__(self, max_num):
#         self.max_num = max_num
#
#     def __iter__(self):
#         return IterRange(self.max_num)
#
# obj = XRange(100)
# for item in obj:
#     print(item)


# -------------------------------------------------------------------------
# 基于可迭代对象和生成器实现自定义range
class Xrange(object):
    def __init__(self, max_num):
        self.max_num = max_num

    def __iter__(self):
        counter = 0
        while counter < self.max_num:
            yield counter
            counter += 1

obj = Xrange(100)
for item in obj:
    print(item)