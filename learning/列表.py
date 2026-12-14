# 列表的创建
# l = []  # 空列表
# l1 = [1, 2, 'a']
# l2 = list(range(10))
# print(l)
# print(l1)
# print(l2)

# 拼接
l1 = [1, 2, 'a', 'a']
l2 = ['x', 'y', 'a']
l3 = l1 + l2
print(l3)  # [1, 2, 'a', 'a', 'x', 'y', 'a']
l4 = l2  # 共享同一个对象
# l2 = l2 + ['a', 'b']  # + 是新建一个列表,然后让 a 这个标签改指向新对象
# print(l2, l4)  # ['x', 'y', 'a', 'a', 'b'] ['x', 'y', 'a']
l2 += ['*', '$']  # += 对列表是原地修改(等价于 extend),它不改标签,而是在对象本身里追加元素
print(l2, l4)  # ['x', 'y', 'a', '*', '$'] ['x', 'y', 'a', '*', '$']


# 列表相乘
# l1 = [1, 2]
# l2 = l1 * 3
# print(l2)  # [1, 2, 1, 2, 1, 2]

# 列表的成员资格判断
# l1 = [1, 2, 'a', 'a']
# print('a' in l1)  # True
# print('w' in l1)  # False
# print('w' not in l1)  # True

# 通过索引取值
# l1 = [1, 2, 'a', 'a']
# print(l1[0])   # 1
# print(l1[-1])  # a
# print(l1[3])   # a
# print(l1[30])   # 报错 超出索引范围 (IndexError: list index out of range)


# 切片
l1 = [1, 2, 'ab', 'ac']
# print(l1[0:-1])  # [1, 2, 'ab']
# print(l1[0:len(l1)])  # [1, 2, 'ab', 'ac']
# print(l1[0:])  # [1, 2, 'ab', 'ac']
# # 带步长的切片步长默认1
# print(l1[0::1])  # [1, 2, 'ab', 'ac']
# print(l1[0:-1:2])  # [1, 'ab']
# print(l1[::-1])  # ['ac', 'ab', 2, 1]  列表取反
# print(l1[::-2])  # ['ac', 2]
# print(l1[3:0:-1])  # ['ac', 'ab', 2]
# print(l1[3::-1])  # ['ac', 'ab', 2, 1]
# print(l1[2:1:-2])  # ['ab']
# print(l1[3:1:-2])  # ['ac']
# print(l1[1:3:-2])  # [] 索引不在[1,3)范围内
# print(l1[-1:-3:-1])  # ['ac', 'ab']

# for循环取值
# l1 = [1, 2, 'ab', 'ac']
# for i in l1:
#     print(i)

# for idx in range(0, len(l1)):
#     print(idx, l1[idx])

# for idx in l1[::-1]:
# for idx in range(len(l1) - 1, -1, -1):  # 最后的-1表示取值方向为从右向左取值
#     print(idx, l1[idx])


# 修改指定索引位置的元素
# l1 = [1, 2, 'ab', 'ac']
# l1[0] = 8
# l1[-1] = 'w'
# print(l1)


# 通过del删除列表中的元素
# l1 = [1, 2, 'ab', 'ac']
# del l1[0], l1[-1]
# print(l1)  # [2, 'ab']
# del l1
# print(l1)  # NameError: name 'l1' is not defined


# 列表的常用方法
# l1 = [1, 2, 'ab', 'ac', 'ab']


# print(l1.count('ab'))  # 2  返回列表中指定元素的个数
# print(l1.index('ab'))  # 2  默认从左向右找指定元素的索引位置，找到就返回
# print(l1.index('ab', 3, len(l1)))  # 4  可以指定区间从左向右找指定元素的索引位置

# res = l1.pop()  # 默认删除列表中的最后一个元素，并且我们能拿到这个删除的元素
# print(res)  # ab
# print(l1)  # [1, 2, 'ab', 'ac']
# res = l1.pop(0)  # 指定索引删除元素，并且我们能拿到这个删除的元素
# print(res)  # 1
# print(l1)  # [2, 'ab', 'ac']

# res = l1.remove('ab')  # 从左到右删除第一个匹配到的元素，并且删除的元素我们拿不到
# print(res)  # None
# print(l1)  # [1, 2, 'ac', 'ab']


# res = l1.append('x')
# print(res)  # None
# print(l1)  # [1, 2, 'ac', 'ab', 'x']

# l2 = ['x','y']
# for i in l2:
#     l1.append(i)
# print(l1)

# l1.extend(l2)
# print(l1)    # [1, 2, 'ab', 'ac', 'ab', 'x', 'y']


# 将指定元素插入到列表的某个索引前面
# l1.insert(1, 'x')
# print(l1)  # [1, 'x', 2, 'ab', 'ac', 'ab']

# l1.clear()  # 清空列表
# print(l1)  # []

# l1 = list(range(100))
# print(l1)
# import random
#
# random.shuffle(l1)  # 将列表中元素顺序打乱
# print(l1)

# sort列表独有
# l1.sort()  # 默认reverse=False升序  # 列表独有
# print(l1)
# l1.sort(reverse=True)  # reverse=True降序
# print(l1)

# l2 = sorted(l1, reverse=True)  # 将排序结果以新列表的形式返回，不会修改原列表 reverse=True降序 默认False升序
# print(l2)
# print(l1)

# s = 'badc'
# s2 = sorted(s)
# print(s2)  # ['a', 'b', 'c', 'd']
# print(''.join(s2))   # abcd

# --------------------------------------------------
# user_list = [['wupeiqi', '123'], ['张开', '666'], ['王战山', '999']]
# for item in user_list:
#     # print(item)
#     print(item[0], item[1])

goods = ["手机", "火车", "跑车", "AK"]
# for item in goods:
#     print(goods.index(item),item)
#
# for i in range(0,len(goods)):
#     print(i,goods[i])

# while True:
#     for i in range(0, len(goods)):
#         print(i, goods[i])
#     choice = input("请输入商品对应的索引：").strip()
#     if choice.upper() == 'Q':
#         break
#     if not choice.isdecimal():
#         print(f'你输入的是{choice}，但我们只接受数字')
#         continue
#
#     choice = int(choice)
#     # if 0 <= choice <= len(goods) - 1:
#     if 0 <= choice < len(goods):
#         print(f'你选择的商品是：{goods[choice]}')
#     else:
#         print('输入的数字不在索引范围内')


# user_list = []
# while True:
#     user = input('user: ').strip()
#     if not user:
#         continue
#     if user.upper() == 'Q':
#         break
#     pwd = input('pwd: ').strip()
#     tmp_li = [user, pwd]
#     user_list.append(tmp_li)
#     print(user_list)
#     if len(user_list) >= 3:
#         print('已经注册了3个用户了，你不能再注册了')
#         break
# print(user_list)