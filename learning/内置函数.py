# abs，绝对值
# v1 = abs(-1)
# v2 = abs(1)
# print(v1,v2)   # 1 1

# pow，次方
# ret = pow(2,5)
# print(ret)  # 32

# sum，求和
# num_list = [11,22,33,44]
# ret = sum( num_list )
# print(ret)  # 110

# divmod，商和余数
# v1,v2 = divmod(92,10)
# print(v1)  # 9
# print(v2)  # 2

# round，保留小数点后几位
# data = round(3.1415,2)
# print(data) # 3.14

# ______________________________________________
# min，最小值
# number_list = [11, 22, 1, 0, 19, 88]
# ret = min(number_list)
# print(ret)   #  0

# max，最大值
# number_list = [11, 22, 1, 0, 19, 88]
# ret = max(number_list)
# print(ret)  # 88

# all，判断内部元素转换成布尔值，是否都是True
# data_list = [11,22,-1,99]
# ret = all(data_list)
# print(ret) # True

# any，是要存在True(类型转换)，整体就是True
# v1 = any([11, 22, 3])
# v2 = any([11, 22, 0])
# v3 = any([11, "", 0])
# v4 = any([None, "", 0])
# print(v1, v2, v3, v4)  # True True True False
# _____________________________________

# hasattr 用于检查对象是否具有指定的属性。这个函数接受两个参数：对象本身和属性的名称（作为字符串）。
# 如果对象具有指定的属性，hasattr 返回 True；否则，返回 False。
#________________________________________________________________________________

# 数字类型转换函数
# int
# v = int("112.686")  # ValueError: invalid literal for int() with base 10: '112.686'
v = int("112")
print(v, type(v))  # 112 <class 'int'>
v1 = int(11.87688799)
print(v1, type(v1))  # 11 <class 'int'>
m = int(False)
print(m, type(m))  # 0 <class 'int'>
n = int(True)
print(n, type(n))   # 1 <class 'int'>

# float
v2 = float(11)
print(v2, type(v2))  # 11.0 # <class 'float'>
v3 = float("16.8768")
print(v3, type(v3))  # 16.8768 <class 'float'>
v4 = float(False)
print(v4, type(v4))   # 0.0 <class 'float'>
v5 = float(True)
print(v5, type(v5))   # 1.0 <class 'float'>

# complex
v6 = complex(False)
print(v6, type(v6))   # 0j <class 'complex'>
v7 = complex(True)
print(v7, type(v7))   # (1+0j) <class 'complex'>
v8 = complex("7.4")
print(v8, type(v8))  # (7.4+0j) <class 'complex'>
v9 = complex(1.5)
print(v9, type(v9))   # (1.5+0j) <class 'complex'>
v10 = complex(5,9)
print(v10, type(v10))  # (5+9j) <class 'complex'>
# v11 = complex('5',9)   # TypeError: complex() can't take second arg if first is a string
# v11 = complex(5,'9')    # TypeError: complex() second arg can't be a string

print(0==0j) # True
# 在Python中，复数的实部和虚部都是以浮点数的形式表示的，即使它们的值是整数
print(int(0j.imag))  # 0  imag获取虚部
print(int((7+8j).real))  # 7 real获取实部
print(9j.imag)  # 9.0
print((6+9j).real)  # 6.0

# ____________________________________________
# 二进制 和 十进制
# 10 -> 2
# v1 = bin(48)
# print(v1)   # 0b110000

# 2 -> 10
# v2 = int("0b1100101",base=2)
# print(v2)  # 101

# 八进制 和 十进制
# 10 -> 8
# v1 = oct(48)
# print(v1)   # 0o60

# 8 -> 10
# v2 = int("0o22324",base=8)
# print(v2)     # 9428

# 十六进制  和 十进制
# 10 -> 16
# v1 = hex(48)
# print(v1)  # 0x30

# 16 -> 10
# v2 = int("0x12a23",base=16)
# print(v2)  # 76323


# ord，根据 文本获取十进制数
# v1 = ord("A")
# v2 = ord("国")
# print(v1, hex(v1), hex(v1)[2:].rjust(4,"0"))  # 65      0x41    0041
# print(v2, hex(v2), hex(v2)[2:].rjust(4,"0"))  # 22269   0x56fd   56fd

# chr 根据十进制获取文本
# ret = chr(22269)
# print(ret)  # 国


# 生成随机字母
# import string
# import random
# ret = random.sample(string.ascii_letters,2)
# print(ret)

# import random
# num = random.randint(65, 90)
# ele = chr(num)
# print(ele)

# 汉字
# import random
# num = random.randint(12144, 12229)
# ele = chr(num)
# print(ele)


# print(len(b'\xe4\xb8\xad\xe5\x9b\xbd\xe8\x81\x94\xe9\x80\x9a'))  # 12

# _______________________________________________________________
# bytes
# print(bytes(12))  # b'\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00\x00'


# callable，是否可执行
# def func():
#     pass
# data_list = [11,22,33,44,func,func]
# for item in data_list:
#     if callable(item):
#         item()
#     else:
#         print(item)

# v1 = 123
# print( callable(v1) )  # False
# def func():
#     pass
# print( callable(func) )  # True

# enumerate，循环过程中自动生成一列（序号）
# goods = ["飞机", "坦克", "迫击炮"]
# for idx, item in enumerate(goods, 10):
#     print(idx, item)
# 10 飞机
# 11 坦克
# 12 迫击炮

# sorted，排序（不会修改原来数据，生成新数据）
# num_list = [0, -1, 88, 19, 76, 3, 77]
# v1 = sorted(num_list)
# print(v1)  # [-1, 0, 3, 19, 76, 77, 88]

# num_list = [0, -1, 88, 19, 76, 3, 77]
# v1 = sorted(num_list,reverse=True)
# print(v1)  # [88, 77, 76, 19, 3, 0, -1]

# name_list = ["alex", "tony", "eric","张三",'tgg']
# v1 = sorted(name_list)
# print(ord('a'), ord('e'), ord('t'), ord('张'), ord('g'))  # 97 101 116 24352 103
# print(v1)  # ['alex', 'eric', 'tgg', 'tony', '张三']
# 注意：字符串的排序是按照首个字符的大小进行排序(unicode)..

# print(ord('1'), ord('2'), ord('0'), ord(' '))   # 49 50 48 32
# name_list = ["2 进阶", "10 退出","1 入门",]
# print(sorted(name_list))   # ['1 入门', '10 退出', '2 进阶']


# name_list = ["2 进阶", "10 退出", "1 入门"]
# def func(x):
#     return int(x.split(" ")[0])  # 2  10  1
# ret = sorted(name_list, key=func)
# print(ret)   # ['1 入门', '2 进阶', '10 退出']