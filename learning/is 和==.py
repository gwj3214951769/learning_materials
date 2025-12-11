# ==，用于比较两个值是否相等。
# is，用于表示内存地址是否一致。

# v1 = []
# v2 = []
# print(v1 == v2)  # True，两个值相等
# print(v1 is v2)  # False，不属于同一块内存

# v1 = []
# v2 = v1
# print(v1 == v2)  # True，两个值相等
# print(v1 is v2)  # True，属于同一块内存

# 节省内存
v1 = None
v2 = None
print(v1 == v2)  # True，两个值相等
print(v1 is v2)  # True，属于同一块内存


