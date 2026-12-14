# goods = ['apple', 'orange', 'banana']
# price = ['20', '24', '32']
# print(price[goods.index('apple')])

# goods_dict = {
#     'apple': 20,
#     'orange': 24,
#     'banana': 32
# }
#
# print(goods_dict['orange'])  # 24


# goods_dict = dict(apple=29, banana=32)
# print(goods_dict)   # {'apple': 29, 'banana': 32}

# 字典的基础操作
# 增
# d = {}
# d['name'] = '王战山'
# print(d)

# 修改
# d['name'] = '王战山1'
# print(d)

# 删除
# del d['name'], d['age']
# del d
# print(d)

# 查
# print(d['name'])

# d = {'name': "zhangkai", 'age': 18}
#
# print('name' in d)  # True
# print('name' not in d)  # False
# print(18 in d)  # False
#
# # 字典不支持索引取值
# d = {1: 1, 'a': 2, 'c': [1, 'a', 2, 3], 1.2: 'a', (1, 2): 1}
# # print(d[0])  # KeyError: 0
#
# print(d[1])
# # 想要成为字典的key,必须是可哈希，即是不可变的数据类型才行


# for循环字典
# d = {'a': 1, 'b': 2, 'c': 3}
# for item in d:   # 默认遍历的是字典的key
#     print(item, d[item])

# print(d.keys())  # dict_keys(['a', 'b', 'c'])
# print(d.values())  # dict_values([1, 2, 3])
# print(3 in d.values())  # True
# for value in d.values():
#     print(value)
# print(d.items())    # dict_items([('a', 1), ('b', 2), ('c', 3)])
# for item in d.items():
#     print(item, item[0], item[1])

# for key, value in d.items():  # key ,value = ("a", 1)
#     print(key, value)


# 常用的方法
# d = {'a': 1, 'b': 2, 'c': 3}
# d1 = {'x': 1, 'c': 5}
# d.update(d1)
# print(d)  # {'a': 1, 'b': 2, 'c': 5, 'x': 1}


# d.clear()
# print(d)  # {}

# print(d.get('a'))  # 1
# print(d.get('w'))   # None 查询键不存在，默认返回None
# print(d['a'])   # 1
# print(d['w'])  # KeyError: 'w'

# print(d.get('w', '没有这个key'))  # 没有这个key
# print(d.get('w', False))  # False


# print(d.setdefault('a'))  # 1
# print(d.setdefault('w'))  # None  取值若没有就设置
# print(d)  # {'a': 1, 'b': 2, 'c': 3, 'w': None}
# print(d.setdefault('w', 0))
# print(d)  # {'a': 1, 'b': 2, 'c': 3, 'w': 0}

# res = d.pop('a')
# print(res)  # 1
# res = d.pop('s')
# print(res)  # KeyError: 's'
# res = d.pop('s', None)
# print(res)  # None

# # res = d.popitem()  # 默认删除最后一个
# # print(res)  # ('c', 3)


# print(d.__contains__('a'))  # True
# print(d.__contains__('w'))  # False
# print('a' in d)   # True

# print(help(dict))
# print(help(dict.clear))

# print(len(d))  # 3
# print(str(d), type(d))  # {'a': 1, 'b': 2, 'c': 3} <class 'dict'>

# import json
# res = json.dumps(d)
# print(res, type(res))  # {"a": 1, "b": 2, "c": 3} <class 'str'>
#
# res1 = json.loads(res)
# print(res1, type(res1))  # {'a': 1, 'b': 2, 'c': 3} <class 'dict'>

# d = {'a': False, 'b': 2, 'c': 3}
# res = sorted(d)
# print(res)   # ['a', 'b', 'c']
#
# res = sorted(d, reverse=True)
# print(res)  # ['c', 'b', 'a']

# d = {'a': 8, 'b': 2, 'c': 3}
# print(sorted(d, key=lambda k: d[k]))  # ['b', 'c', 'a']  根据value排序

# user_info = {
#     "name": "王战山",
#     "age": 18,
#     "info": {
#         "tel": "8848",
#         'addr': '北京'
#     },
#     'hobby': ["xx", "oo"]
# }
# print(user_info["info"]["addr"])  # 北京
# print(user_info["hobby"][1])



# user_dict = {}
# while True:
#     user = input('user:').strip()
#     if not user:
#         continue
#     if user in user_dict:
#         print('该用户已存在')
#         continue
#     pwd = input('pwd:').strip()
#     user_dict[user] = pwd
#     print('用户插入成功')
#     print(user_dict)
#     if len(user_dict) >= 3:
#         break



# user_list = [{"name": "zhangkai", "age": 18, "email": "a@pp.com"},
#              {"name": "zhangkai1", "age": 20, "email": "a@pp.com"},
#              {"name": "zhangkai2", "age": 22, "email": "a@pp.com"},
#              {"name": "zhangkai3", "age": 23, "email": "a@pp.com"},
# ]
#
# while True:
#     user = input('user:').strip()
#     if not user:
#         continue
#     # 用户不允许重复
#     flag = False
#     for item in user_list:
#         if user == item['name']:
#             print('该用户已存在')
#             flag = True
#             break
#     if flag:
#         print('该用户已存在')
#         continue
#     pwd = input('pwd:').strip()
#     email = input('email:').strip()
#     user_list.append({'name': user, 'pwd': pwd, 'email': email})
#     print('用户插入成功')
#     print(user_list)
#     if len(user_list) >= 3:
#         break

