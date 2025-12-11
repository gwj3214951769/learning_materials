# #大写
# name = "root"
# res = name.upper()
# print(res)  # ROOT
# print(name) # root

# #小写
# name = "root"
# res = name.upper()
# print(res)  # ROOT
# print(name) # root
# --------------------------------------------------
# 需求：循环提示用户输入姓名，再基于f-string格式化输出：恭喜xxx，获得500w奖金。
#	   - 如果输入 q/Q则停止
#      - 输入其他，则继续

# while True:
#     name = input("姓名：")
#     if name.lower() == "q":
#         break
#     print(f"恭喜{name}，获得500w奖金")


# # isdecimal，判断字符串是不是整数
# choice = "123"
# ret = choice.isdecimal()
# print(ret) # True / False

# choice = input('请输入数字：')
# if choice.isdecimal():
#     print(f"是数字 {int(choice) + 100}")
# else:
#     print("不是数字")

# --------------------------------------------------------
# 扩展+案例
#                0       1       2          3
#                       -3          -2         -1
# goods_list = ["宝马M3", "宝马X5", "奔驰s650", "奥迪Q7"]
#
# idx = 0
# for item in goods_list:
#     print(idx, item)
#     idx = idx + 1
#
# choice = input("请输入序号：")  # "1"
# if choice.isdecimal():
#     num = int(choice)
#     print(goods_list[num])
# else:
#     print("序号必须是数字")


# # startswith / endswith  以什么开头 / 结尾
# text = "中国联通"
#
# if text.startswith("中国"):
#     print("是")
# else:
#     print("否")
#
# if text.endswith("联通"):
#     print("是")
# else:
#     print("否")

# ----------------------------------------------------------------
# replace替换
# text = "中国联通青海男神李东宁"
#
# v1 = text.replace("联通","移动")
#
# print(text) # "中国联通青海男神李东宁"
# print(v1)   # "中国移动青海男神李东宁"


# text = "中国联通青海男神李东宁"
# text = text.replace("联通", "移动")
# print(text)  # "中国移动青海男神李东宁"
# -----------------------------------------------
# 案例：用户输入一段文本，请将文本中的 移动、联通、电信 替换成 **

# 我在中国移动办了张卡，换成了电信，更垃圾了，最后换成联通，完美。
# text = input("文本：")
# v1 = text.replace("移动","**")
# v2 = v1.replace("电信","**")
# v3 = v2.replace("联通",'**')
# print(v3)

# text = input("文本：")
# text = text.replace("移动","**")
# text = text.replace("电信","**")
# text = text.replace("联通",'**')
# print(text)

# text = input("文本：")
# res = text.replace("移动", "**").replace("电信", "**").replace("联通", "**")
# print(res)

# text = input("文本：")
# key_list = ["移动", "电信", "联通"]
# for key in key_list:
#     text = text.replace(key, "**")
# print(text)
# ---------------------------------------------------

# split切割（左边开始切割）
text = "武沛齐,30,xxx@live.com"
data_list = text.split(",")
print(data_list)  # ['武沛齐', '30', 'xxx@live.com']

text = "武沛齐,30,xxx@live.com"
data_list = text.split(",", maxsplit=1)
print(data_list)  # ['武沛齐', '30,xxx@live.com']

# rsplit切割（右边开始切割）
text = "武沛齐,30,xxx@live.com"
data_list = text.rsplit(",")
print(data_list)  # ['武沛齐', '30', 'xxx@live.com']

text = "武沛齐,30,xxx@live.com"
data_list = text.rsplit(",", maxsplit=1)
print(data_list)  # ['武沛齐,30', 'xxx@live.com']
