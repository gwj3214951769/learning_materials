# 1. is和==的区别？
# is用来比较两个变量值的内存地址是否一致
# ==比较的是值是否一样


# 列表
# 列表如何创建
# li = []
# li = list()
# li = list('abc')
# print(li)

# 列表允许元素重复
# 列表支持 相加/拼接 +
# 相乘 *
# 索引取值
# 切片
# 列表地常用方法
# li = [1,2,3]
# li.append(12)  # 追加一个元素到列表的尾部
# li.insert(0,'a')  # 插入元素到指定索引之前，那么插入之后，该索引位置后的元素都要向右移动一位
# li.extend(['a','w','z'])
# print(li)
# # res = li.pop()  # 默认从末尾删除，将删除的元素返回给我们
# res = li.pop(4)   # 也可以指定索引位置删除
# # print(res)
# print(li)
# res = li.remove(1)  # 默认从左到右找到指定的元素进行删除，它不会将删除的元素给我们
# print(res)  # None
# print(li)

# li = [1,2,3,'a']
# print(li.count('a'))  # 统计元素出现的次数
# li.clear()   # 清空列表
# li.sort(reverse=True)  # 默认升序排序，指定reverse参数为True，表示降序排序
# # sort是列表独有的排序方法，而且是原地排序，也就是说是对原始列表进行直接排序，是破坏性的排列1方式
# res = sorted(li,reverse=True)  # 是公共的排序的内置函数,而且不是破坏性的排序，因为它将排序结果以新列表的形式返回，不会修该原始数据
# print(res)
# print(li)

# li = [1,2,3]
# print(li)  # [1, 2, 3]
# li.reverse()  # 原地反转列表中的元素
# print(li)  # [3, 2, 1]
# 列表的使用，建议存放同一类型的数据，不容易出问题


# 元组
# 特点：不可变类型;所以不允许修改,但它本身允许存放可变类型的元素，
# li = [4, 5, 6]
# t = (1, 2, 3, li)
# 能索引取值、切片、相加+、相乘*、for循环
# max min len
# 创建要注意
# t = ()  # 空元组
# print(t, type(t))
# t1 = ('zhangkai')
# t2 = ('zhangkai',)  # 如果元组内部只有一个元素，那么请务必加个逗号，否则就不是元组
# print(t1, type(t1))
# print(t2, type(t2))


# 元组和列表的比较
# 遍历
# 存储
# 创建速度


# 字典
# 键值对形式进行存储数据的
# 字典没有索引、不能按照索引取值
# 字典创建
# d = {}  # 推荐
# d1 = dict()
# d2 = dict(name='张开',age=18)  # 带有初始值的字典
# print(d, d1, d2)

# 增删改查
# d = {}
# d['name'] = 'zhangkai'
# d['name'] = 'zhangshan'  # 如果字典中已经存在了该键，那么就会覆盖更新其值
# del d['name'],d['age']
# res = d['name']
# d.get('name')
# print(d.setdefault('name'))
# print(d)


# 常用的方法
d = {}
d.update({'a': 1})  # 用外部的字典，更新当前的字典，如果键存在，则更新其对应的值，键不存在，就添加
# d.get()  # 获取键对应的值，  键不存在，默认返回None
# value = d.pop('a')  # 删除指定的键值对
# print(value)  # 1
# value = d.popitem()  # 默认从字典的末尾往前删除
# print(value)  # ('a', 1)
# d.clear() # 清空字典
# d.items()  # 以列表套元组的形式返回字典所有的键值对  dict_items([('a', 1)])
# print(d.items())
# for key, value in d.items():
#     print(key, value)

# d.keys()  # 返回所有的键
# d.values()  # 返回所有的value

# for 直接循环字典时，默认循环拿到的是键
# for i in d:
#     print(i)

# 关于字典的key,必须是不可变类型，int float str tuple(内部也必须是不可变类型)
# 字典的value可以是任意类型


# 集合
# 特点: 不允许元素重复的无序类型，不能索引取值，不能切片，也不能相加和相乘，但它支持for循环，可以用来去重复
# s = {1, 2}
# 集合在创建时，
# s = set()  # 创建一个空集合
# s1 = {}  #字典

# 集合的常用方法
# s = {1, 2}
# s.add('a') # 添加元素
# s.discard(2)  # 删除元素，返回None，如果元素不存在不报错
# s.remove(2)   # 删除元素，如果元素不存在，报错
# s.clear()  # 清空集合
# s.update()  # 用新的集合更新到当前集合，如果有重复，执行去重操作


# 集合的运算
# 交集：两个或多个集合的交集。
# 并集： 既包含了两个集合的所有元素，并且重复的元素只会出现一次（去重）。
# 差集：返回移除两个或多个集合中重复元素后的新集合，也就是只保留我自己（独有的）

# 三元运算和推导式
# 三元运算可以认为是if/else的简写形式
# res = 1 if 0 != 0 else 0
# print(res)

# 推导式
# 列表推导式，可以加简单的if条件，但没有else
# print([i for i in range(1,101) if i % 2 == 0])
# 字典推导式
# print({i: None for i in range(10)})
# 集合推导式
# print({i for i in range(10)})


dict = {'k1': 'v1', 'k2': 'v2', 'k3': [11, 22, 33]}
# for i in dict:
#     print(i)
# for key in dict.keys():
#     print(key)
# for value in dict.values():
#     print(value)
# for key, value in dict.items():
#     print(key, value)

# dict['k4'] = 'v4'
# dict.update({'k4': 'v4'})
# print(dict)

# dict['k1'] = 'alex'
# print(dict)

# d = {}
# li = [11, 22, 33, 44, 55, 66, 77, 88, 99, 90]
# d['k1'] = [i for i in li if i >= 66]
# d['k2'] = [i for i in li if i < 66]
# print(d)

# li = [11, 22, 33, 44, 55, 66, 77, 88, 99, 90]
# d = {}
# for i in li:
#     if i >= 66:
#         d.setdefault('k1', []).append(i)
#     else:
#         d.setdefault('k2', []).append(i)
# print(d)

s = "abcd"
# for i in s:
#     print(i)

# m = 0
# while m < len(s):
#     print(s[m])
#     m += 1

l = [i for i in range(101) if i % 2 == 0]
print(l)

# s = "asdfer"
# for i in s:
#     print(s)
# for _ in s:
#     print(s)


lst = ['周老二', '周星星', '麻花藤', '周扒皮']
print(lst)
for idx in range(len(lst) -1, -1, -1):
    print(idx)
    if lst[idx].startswith('周'):
        lst.pop(idx)
print(lst)

