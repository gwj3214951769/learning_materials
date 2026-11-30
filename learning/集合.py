


# 集合中的元素必须是不可变的，这意味着集合中的元素可以是整数、浮点数、字符串、元组等，但不能是列表、字典或其他集合。
# 集合的创建
# d = {}  # 如果定义一个空的大花括号，那就是在定义空字典
# 定义一个空集合，必须按照如下定义
# s1 = set()
# print(s1, type(s1))

# 集合去重
# l = [1, 1, 3, 2, 1]
# s1 = set(l)
# print(s1)

# 集合不支持：索引，切片，复制，拼接

# for循环集合
# for i in set(range(10)):
#     print(i)

# 集合的常用方法
s1 = {1, 2, 3, 4, 5, 6, 7, 8, 9, 10}
# print(s1.pop())  # 1  随机删除，但由于解释器优化的原因，删的应该是第一个元素
# print(s1.remove(2))  # None  删除指定元素，但删除的元素不存在的话，就会报错
# print(s1)  # {1, 3, 4, 5, 6, 7, 8, 9, 10}
# s1.remove(22)  # KeyError: 22

# print(s1.discard(6))  # None
# print(s1)  # {1, 2, 3, 4, 5, 7, 8, 9, 10}
# s1.discard(22)  # 删除指定元素，如果元素不在，则什么也不做

# s1.update({'a', 'b', 'c'})  # 用一个新的集合更新到当前集合中
# print(s1)  # {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 'a', 'c', 'b'}

# s1.add('a')  # 添加元素
# print(s1)  # {1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 'a'}

# s1.clear() # 清空集合
# print(s1)  # set()

# ------------------ 集合的运算 ---------------
# 交集
# learn_python = {'小a', '小b', '小c', '小麻雀', '葫芦娃'}
# learn_linux = {'小c', '小d', '小e', '小东北', '小麻雀'}
#
# new_set1 = learn_python.intersection(learn_linux)
# print(new_set1)  # {'小麻雀', '小c'}
#
# new_set2 = learn_python & learn_linux
# print(new_set2)  # {'小麻雀', '小c'}
#
# print(learn_python)  # {'小a', '小c', '小麻雀', '葫芦娃', '小b'}


# 并集
# learn_python = {'小a', '小b', '小c', '小麻雀', '葫芦娃'}
# learn_linux = {'小c', '小d', '小e', '小东北', '小麻雀'}
#
# new_set1 = learn_python.union(learn_linux)
# print(new_set1)  # {'小d', '小e', '小麻雀', '小东北', '小a', '葫芦娃', '小c', '小b'}
#
# new_set2 = learn_python | learn_linux
# print(new_set2)  # {'葫芦娃', '小东北', '小c', '小d', '小b', '小e', '小a', '小麻雀'}


# 差集
# learn_python = {'小a', '小b', '小c', '小麻雀', '葫芦娃'}
# learn_linux = {'小c', '小d', '小e', '小东北', '小麻雀'}
#
# new_set1 = learn_python.difference(learn_linux)
# print(new_set1)  # {'小b', '小a', '葫芦娃'}
#
# new_set2 = learn_python - learn_linux
# print(new_set2)  # {'小a', '葫芦娃', '小b'}
#
# print(learn_python)  # {'小c', '小a', '小麻雀', '葫芦娃', '小b'}


# 对称差集
learn_python = {'小a', '小b', '小c', '小麻雀', '葫芦娃'}
learn_linux = {'小c', '小d', '小e', '小东北', '小麻雀'}

new_set1 = learn_python.symmetric_difference(learn_linux)
print(new_set1)  # {'小东北', '小e', '葫芦娃', '小a', '小d', '小b'}

new_set2 = learn_python ^ learn_linux
print(new_set2)  # {'小东北', '小e', '葫芦娃', '小a', '小d', '小b'}

