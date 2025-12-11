# 元组创建

# t = ()
#
# t1 = ('zhangkai')
# t2 = ('zhangshan',)
# t3 = (1)
# t4 = (5,)
# print(t, type(t))  # () <class 'tuple'>
# print(t1, type(t1))  # zhangkai <class 'str'>
# print(t2, type(t2))  # ('zhangshan',) <class 'tuple'>
# print(t3, type(t3))  # 1 <class 'int'>
# print(t4, type(t4))    # (5,) <class 'tuple'>


# 索引和切片，跟列表一样
# t = ('a','b','c','d','e')
# print(t[0])  # a
# print(t[3])   # d
# print(t[-1])  # e
# print(t[0:3])  # ('a', 'b', 'c')
# print(t[0::2]) # ('a', 'c', 'e')

# 元组是不可变的，即不能修改元组的顶层元素的值
# t = ('a','b','c','d','e')
# t[0] = "w"  # TypeError: 'tuple' object does not support item assignment

# 但如果元组中有包含可变类型的元素的话，就能修改其子元素的值
# l1 = [1, 2, 3]
# t = ('a', 'b', 'c', 'd', 'e', l1)
# print(t)  # ('a', 'b', 'c', 'd', 'e', [1, 2, 3])
# t[-1][0] = 'e'
# print(t)  # ('a', 'b', 'c', 'd', 'e', ['e', 2, 3])

# 拼接/相乘/成员资格判断
# t = ('a', 'b')
# t2 = (1, 2)
# t3 = t + t2
# t4 = t * 2
# print(t3)  # ('a', 'b', 1, 2)
# print(t4)  # ('a', 'b', 'a', 'b')
# print('a' in t)  # True
# print('a' not in t)  # False

# 打包与解包

# t = 'a', 'b', 3
# print(t) # ('a', 'b', 3)
# x, y, z = t
# print(x, y, z) # a b 3

# x, y = 1, 2
# print(x, y)  # 1 2
# t = x, y
# print(t)  # (1, 2)

# x, y = 0, 1
# while x < 8:
#     x, y = y, x + 1
#     print(x)

# t = ('a','b')
# # del t[0]  # TypeError: 'tuple' object doesn't support item deletion
# del t

# t = ('a', 'b')
# for i in t:
#     print(i)

# print(tuple([1, 2, 3]))  # (1, 2, 3)
# print(max((1, 2, 3)))   # 3
# print(min((1, 2, 3)))   # 1
# print(len((1, 2, 3)))   # 3
# print(sum((1, 2, 3)))   # 6

# from sys import getsizeof
#
# l = [1, 2, 3, 4, 5]
# t = (1, 2, 3, 4, 5)
# print(getsizeof(l))   # 120 (字节)
# print(getsizeof(t))    # 80 (字节)

# l = [1, 2, 3, 4, 5]
# t = (1, 2, 3, 4, 5)
# print(hash(t))  # -5659871693760987716
# print(hash(l))  #  TypeError: unhashable type: 'list'

# import hashlib
#
# md5 = hashlib.md5()
# f = open(r'./mysql-5.7.31-winx64.zip', 'rb')
# for i in f:
#     md5.update(i)
# print(md5.hexdigest())    # b606d1dd2a0a2c06e7d9b9ffc7b4dc94


# datas = ("京A1192", "沪B99999", "京A887833", "黑A887833", "京A887833")
# li = []
# for i in datas:
#     # if "京" in i:
#     #     li.append(i)
#     if i.startswith("京"):
#         li.append(i)
# print(li)



# import random
# poker_list = []
# user_list = ["alex", "ajmj", "wilnn"]
# color_list = ['梅花', '黑桃', '红桃', '方块']
# l1 = [('大王','0.5'),('小王',0.5)]
# poker_list.extend(l1)
# for color in color_list:
#     print(color)
#     for i in range(2, 11):
#         poker = (f'{color}{i}', i)
#         poker_list.append(poker)
#     for j in ['J','Q','K','A']:
#         poker = (f'{color}{j}', 0.5)
#         poker_list.append(poker)
# # print(len(poker_list), poker_list)
# for user in user_list:
#     index = random.randint(0, len(poker_list)-1)
#     poker = poker_list.pop(index)
#     print(f"给[{user}],发了一张牌{poker[0]},得分是{poker[1]}")
