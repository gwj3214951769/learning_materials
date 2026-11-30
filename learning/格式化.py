# name = input("姓名：")
# age = input("年龄：")
#
# # "我叫xx,今年xx岁"
# text = "我叫" + name + "，今年" + age + "岁"
# print(text)

# --------------------
# # %
# name = "武沛齐"
# age = 18
#
# text = "我叫%s，今年%s岁" % (name, age)
# print(text)

# name = "武沛齐"
# age = 18
#
# text = "我叫%(n1)s，今年%(n9)s岁" % {"n1": name, "n9": age}
# print(text)


# # format
# text = "我叫{0},今年{1}岁".format("武沛齐", 19)
# print(text)
#
# name = "武沛齐"
# age = 19
#
# text = "我叫{0},今年{1}岁".format(name, age)
# print(text)
#
# text = "我叫{0},今年{1}岁，真实姓名:{0}".format("武沛齐", 19)
# print(text)

# text = "我叫{},今年{}岁".format("武沛齐", 19, 1)
# print(text)
#
# text = "我叫{},今年{}岁,真实姓名:{}".format("武沛齐", 19, "武沛齐")
# print(text)


# v1 = "我叫%s，今年%s岁" % ("武沛齐", 123)
# print(v1)
#
# v2 = "我叫{},今年{}岁".format("武沛齐", 19)
# print(v2)
#
# v0 = "我叫%s，今年%s岁"
# v1 = v0 % ("武沛齐", 123)
# v2 = v0 % ("张开", 28)
# print(v1)
# print(v2)


# v0 = "我叫{},今年{}岁"
# v1 = v0.format("武沛齐", 123)
# v2 = v0.format("张开", 123)
# print(v1)
# print(v2)

# text = "我是台湾{中国的身份}的一名中学生，名字叫:%s，今年%s岁。" % ("武沛齐", 19)
# print(text)

# text = "我的手机电池剩余50%s的使用时间,{}".format("武沛齐")
# print(text)

# -----------------------------------------------
# f-string(py3.6+)

# name = input("姓名：")
# age = input("年龄：")
#
# text = f"我的名字{name},今年{age}岁"
# print(text)

# name = input("姓名：")
# age = 10
#
# text = f"我的名字{'欧阳' + name},今年{age + 1}岁"
# print(text)

# v4 = range(1, 5, -1)
# print(v4)
# print(type(v4))
# print(list(v4))
# print(len(v4))

# v4 = range(5, -1, -1)
# print(v4)
# print(list(v4))

# print("开始")
# for x in range(4, -1, -1):
#     user = input("用户名：")
#     pwd = input("密码：")
#     if user == "root" and pwd == "qwe":
#         print("登录成功")
#         break
#     else:
#         message = f"登录失败，剩余次数{x}"
#         print(message)
# print("结束")



text = "nb_%s" % 888
print(text)  # nb_888


