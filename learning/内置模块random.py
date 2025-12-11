import random

# 1.随机整数
# v1 = random.randint(10, 20)
# print(v1)

# 2.随机小数
# v1 = random.uniform(10, 20)
# print(v1)

# 3.随机选择一个
# v1 = random.choice([11, 22, 33, 44, 55])
# v1 = random.choice((11, 22, 33, 44, 55))
# print(v1)

# 4.随机选择多个
# v1 = random.sample([11, 22, 33, 44, 55], 3)    #从中选择几个数放到列表中
# # v1 = random.sample((11, 22, 33, 44, 55), 2)              # #从中选择几个数放到列表中
# print(v1)

# 5.打乱顺序
# num_list = [11, 22, 33, 44, 55]
# print(num_list)
# random.shuffle(num_list)
# print(num_list)


# ---------------------------------------------------------
a = (
    "aaaaaaaaaaaaaaaaaa"
    "aaaaaaaaaa"
    "aaaaaa"
    "aa"
)

b = ("tweuwhxd" +
     "wuojjdocjsjscdcdcc" +
     "sssssssssssssssssssss")

c = "ssajashkaa" \
    "w9qwwqq0w08ee8ee" \
    "rwwrwerewrwe"

print(a)  # aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa
print(b)  # tweuwhxdwuojjdocjsjscdcdccsssssssssssssssssssss
print(c)  # ssajashkaaw9qwwqq0w08ee8eerwwrwerewrwe
# ---------------------------------------------------------------
# user_list = []
# for i in range(1,301):
#     user_list.append("工号-" + str(i))
# # print(user_list)
# lucky_list = random.sample(user_list,3)
# print(lucky_list)

# user_list = []
# with open("db1.txt", "r", encoding='utf-8') as f:
#     for line in f:
#         line = line.strip()
#         if line:
#             user_list.append(line)
# lucky_list = random.sample(user_list, 3)
# print(lucky_list)
