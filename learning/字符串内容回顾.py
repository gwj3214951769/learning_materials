import keyword

print(
    keyword.kwlist)  # 关键字 ['False', 'None', 'True', 'and', 'as', 'assert', 'async', 'await', 'break', 'class', 'continue', 'def', 'del', 'elif', 'else', 'except', 'finally', 'for', 'from', 'global', 'if', 'import', 'in', 'is', 'lambda', 'nonlocal', 'not', 'or', 'pass', 'raise', 'return', 'try', 'while', 'with', 'yield']

print(len(keyword.kwlist))  # 35
print(keyword.iskeyword('ada'))  # 是否是关键字
print(keyword.iskeyword('or'))
# sum  # builtins(内置函数)

PORT = 3306  # 大写（程序员默认为常量一般不进行更改，python没有常量的说法）

print(__file__)  # 当前文件的绝对路径

# num = 6
# count = 0
# while count < 3:  # while/else
#     res = input('猜一猜：')
#     res = int(res)
#     if res == num:
#         print('恭喜！你猜中了')
#         break
#     elif res > num:
#         print('大了')
#     else:
#         print('小了')
#     count += 1
# else:
#     print('太笨了你....')


# s = "321"
# for i in s:
#     print(f'倒计时{i}秒')
# print("出发！")


# num = 6
# count = 0
# for i in range(3):  # for/else
#     res = input('猜一猜：')
#     res = int(res)
#     if res == num:
#         print('恭喜！你猜中了')
#         break  # 跳出循环不走else
#     elif res > num:
#         print('大了')
#     else:
#         print('小了')
# else:
#     print('太笨了你....')  # 循环正常走就执行else

# # 字符串的定义
# s1 = 'abc'
# s2 = "abc"
# s3 = """abc"""
# s4 = '''abc'''
# print(s1, s2, s3, s4)

# s = "123a4b5cd"
# print(s[0::2])  # 1345d
# print(s[0:-1:2])  # 1345
# print(s[::2])  # 1345d
# print(s[::])  # 123a4b5cd

# name = '张开'
# age = 18
# # s = '我是%s' % name
# # s = '我是%s,我的年龄是%s' % (name, age)
# # print(s)
#
# # 推荐使用format
# print('我是{}，我的年龄是{}'.format(name, age))
#
# # f-string
# print(f'我是{name}，我的年龄是{age}')

# s = 'abca'
# print(s.count('a'))  # 2
# print(s.find('w'))  # 如果字符串没有指定字符，str.find返回-1
# print(s.find('c'))  # 2
# print(s.index('a'))  # 0
# print(s.index('w'))  # 如果字符串没有指定字符，str.index报错（ValueError: substring not found）


# s = '开车，嘟嘟嘟'
# # 只能填充一个字符，否则报错
# # print(s.center(20, '*%'))  # 报错（TypeError: The fill character must be exactly one character long）
# print(s.center(20, '*'))  # *******开车，嘟嘟嘟*******  (总长度20填充*)
# print(s.center(20, '%'))

# 原生(始)字符串
s = r'a\nb\tc'
s1 = r'E:\python 3.10.4\python.exe'
print(s)
print(s1)
