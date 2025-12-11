# count = 0
# l = [1, 2, 3, 4, 5]
# for i in l:
#     count += 1
# print(count)  # 5
#
# print(len(l))  # 5


# 函数的定义与调用
# print(dir())  # ['__annotations__', '__builtins__', '__cached__', '__doc__', '__file__', '__loader__', '__name__', '__package__', '__spec__']

# 函数被定义后 函数名加(),才能执行函数内的代码 foo()
# 函数一处定义多处调用
# def foo():
#     print('foo')
#     return 1
# foo()

# print(dir())  # ['__annotations__', '__builtins__', '__cached__', '__doc__', '__file__', '__loader__', '__name__', '__package__', '__spec__', 'foo']

# if 1:
#     foo()

# print(foo)  # <function foo at 0x0000025C062C3E20>
# f1 = foo
# print(f1)  # <function foo at 0x0000025C062C3E20>

# f1()
# foo()

# foo()
# res = foo()
# print(res)


# def foo():
#     """ xxx """
#     return 1
#
# def bar():
#     pass
#
# bar.a = foo()
# bar.b = 3
# print(bar.a)   # 1
# print(bar.b)   # 3


# 函数的返回值
# 如果函数内部没有显示写return，那么该函数默认返回None，作为默认的返回值
# 如果函数内部显示写return，return什么，我们就能接收到什么

# 返回1个值
# def foo():
#     """ xxx """
#     print('foo')
#     return 1
#
#
# res = foo()
# print(res)
# print(res == 1)  # True

# 返回多个值，默认以元组的形式返回多个值
# def foo():
#     """ xxx """
#     print('foo')
#     return 1, 2, 3
#
# res = foo()
# print(res)  # (1, 2, 3)

# return的特点
# return之后的代码不执行
# 只要函数内部执行代码遇到return时，就会立即结束该函数的执行，return之后的代码不执行
# def foo():
#     """ xxx """
#     print('foo')
#     return 1, 2, 3
#     print(11111)
# foo()  # foo


# 函数可以当作另一个函数的参数
# def bar():
#     a = 1
#     print('a =', a)
#
#
# def foo(b):
#     print(b)
#     b()
#
# bar()  # a = 1
# print(bar)  # <function bar at 0x000001C315D63E20>
# foo(bar)  # <function bar at 0x000001C315D63E20>   a = 1


# def bar():
#     a = 1
#     print('a =', a)
#
# def foo():
#     print('foo')
#     return bar
#
# res = foo()
# print(res)  # <function bar at 0x000001FF724A3E20>
# res()  # a = 1


# 函数可以当作容器的元素
# def add():
#     print('add function')
# def update():
#     print('update function')
# def select():
#     print('select function')
# def delete():
#     print('delete function')
#
# dic = {'add':add, 'update':update, 'select':select, 'delete':delete}
# while 1:
#     cmd = input('Enter command: ').strip()
#     if cmd in dic:
#         dic[cmd]()
#     elif cmd == 'q':
#         print('goodbye')
#         break
#     else:
#         print('Error command')
#         continue


# def foo():
#     """ xxx """
#     print('foo')
#     return 1, 2, 3
# li = [foo, foo,]
# print(li) # [<function foo at 0x000001DA9AAF3E20>, <function foo at 0x000001DA9AAF3E20>]
# li[0]()
# li[1]()

# def foo2(value=None):
#     print(value)
#
# foo2()    # None
# foo2(value=2)   # 2
# foo2(3)  # 3


# def foo(v1=1, v2=2):
#     print(v1, v2)
#
# foo()  # 1 2
# foo(5)  # 5 2
# foo(3,4)  # 3 4
# foo(v2=8, v1=2)  # 2 8


# def foo(*args):    # *args 接收任意长度的位置参数，并收集到元组中
#     print(args)
#
#
# foo(1, 2, 3, 4)  # (1, 2, 3, 4)
# foo('a')  # ('a',)
# foo()  # ()


# def foo5(value, *args):
#     print(value, args)
#
# foo5(1, 2, 3, 4, 5, )  #  1 (2, 3, 4, 5)


# def foo6(*args, value):
#     print(args, value)
#
# foo6(1, 2, 3, 4, value=5)  # (1, 2, 3, 4) 5


# **kwargs接收任意长度的key=value格式的参数，并收集到字典中。请牢记，**kwargs如果和别的形参搭配使用时，必须在所有参数的最右侧使用。
# def foo7(**kwargs):
#     print(kwargs)
#
# foo7()   # {}
# foo7(a=1,b=2)   # {'a': 1, 'b': 2}


# def foo8(*args, **kwargs):
#     print(args, kwargs)
# foo8()  # () {}
# foo8(1, 2, 3, 4, a=5, b=6 )   # (1, 2, 3, 4) {'a': 5, 'b': 6} 普通位置参数    被*args接收，关键字参数被**kwargs接收
# foo8(1, 2, 3, 4)  # (1, 2, 3, 4) {}
# foo8(a=5, b=6)  # () {'a': 5, 'b': 6}


# args的聚合和打散
# def foo(*args):
#     print(args)      # (1, 2, 3, 4)
#     print(*args)     # 1 2 3 4
# foo(1, 2, 3, 4)

# def foo():
# def foo(b):
# def foo(a, b):
# def foo(a, b=None):
# def foo(a=None, b=None):
# def foo(*args, **kwargs):


# s = 'aaa'
# # print(s.count('a'))
# def count_a(s):
#     count = 0
#     for i in s:
#         if i == 'a':
#             count += 1
#     return count
#
# print(count_a(s))
#
# def len_z(s):
#     if len(s) > 5:
#         return True
#
#     return False
#
# s = "11"
# print(len_z(s))
#
# def big(a,b):
#     if a > b:
#         return a
#     return b
#
# print(big(3,4))

# def foo(file_path, text):
#     text_list = []
#     with open(file_path, mode='r', encoding='utf-8') as f:
#         for line in f:
#             if text in line:
#                 text_list.append(line.strip())
#     print(text_list)
#     return text_list
#
# foo(r'./db.txt', '中')

# def foo():
#     return 1, 2, 3
#
# a, b, c = foo()
# print(a, b, c)  # 1 2 3


import os
file_path = './files/user.txt'
def check_file_exist():
    """ 检查文件是否存在，不存在则创建 """
    if not os.path.exists(file_path):
        open(file_path, 'w').close()
def check_user_exist(user, pwd=None):
    """ 读文件，检查用户，密码是否存在，存在返回True，不存在返回False """
    with open(file_path, 'r', encoding='utf-8') as f:
        if pwd:
            for i in f:
                u, p = i.strip().split('|')
                if user == u and pwd == p:
                    return True
            else:
                return False
        else:
            for i in f:
                if user == i.strip().split('|')[0]:
                    return False
            else:
                return True
def login():
    print('登录')
    while True:
        user = input('user:').strip()
        if not user:
            continue
        pwd = input('pwd: ').strip()
        if not pwd:
            continue
        res = check_user_exist(user, pwd)
        if res:
            print('登陆成功')
            break
        else:
            print('登录失败')
def register():
    print('注册')
    check_file_exist()
    while True:
        user = input('user:').strip()
        if not user:
            continue
        res = check_user_exist(user)
        if not res:
            print('该用户已存在')
            continue
        pwd = input('pwd: ').strip()
        if not pwd:
            continue
        with open(file_path, 'a', encoding='utf-8') as f:
            f.write(user + '|' + pwd + '\n')
            print('注册成功')
            break
def q():
    exit("886")
def main():
    d = {"1": ['登录', login], "2":['注册', register], "3": ['退出', q]}
    while True:
        for key, value in d.items():
            print(key, value[0])
        choice = input('根据序号：').strip()
        if d.get(choice, False):
            d[choice][1]()
        else:
            print('输入的功能序号不存在')
main()