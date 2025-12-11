# name = "中国联通广西分公司"
# # 长度
# v1 = len(name)
# print(v1)  # 9
#
# v2 = len("root")
# print(v2)  # 4

# # 索引
# #       0 1 23 4 5
# #          -3 -2 -1
# name = "中国广西联通"
# print(name)
# print(name[1])
# print(name[3])
# print(name[-1])
# print(name[-2])

# ---------------------------
# # 案例：长度+while循环+索引，给你 "中国广西联通" 输出每一个字符
# name = "中国广西联通"
# idx = 0
# while True:
#     print(name[idx])
#     idx = idx + 1
#     if idx >= len(name):
#         break
#
#
# name = "中国广西联通"
# idx = 0
# while idx < len(name):
#     print(name[idx])
#     idx = idx + 1
# ______________________________________

# # 切片 (索引和切片支持负值)
# #       0 1 23 4 5
# name = "中国广西联通"
#
# print(name[0:3])  # 中国广
# print(name[1:3])  # 国广
# print(name[:4])  # 中国广西
# print(name[2:])  # 广西联通
# print(name[1:-1])  # 国广西联

# ---------------------------------
# # for循环
# v1 = "中国联通"
# for item in v1:
#     print(item)
#
# v2 = [11,22,33,44]
# for item in v2:
#     print(item)

# in包含
if "下课" in "赶紧下课吧":
    print("在")
else:
    print("不在")


if "移动" in ["联通","中国移动","电信"]:
    print("在")
else:
    print("不在")