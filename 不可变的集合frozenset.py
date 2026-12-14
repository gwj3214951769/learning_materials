# frozenset 是 set 的"冻结版":内容创建后不能改,因此可哈希,能放进 dict 的 key 或 set 的元素里。
# 构造
f = frozenset()                    # frozenset()      空
print(f)
f1 = frozenset([1, 2, 2, 3])        # frozenset({1, 2, 3})  自动去重
print(f1)
f2 = frozenset("abc")               # frozenset({'a', 'b', 'c'})
print(f2)
f3 = frozenset({1, 2})              # frozenset({1, 2}) 从 set 转
print(f3)
f4 = frozenset(range(3))            # frozenset({0, 1, 2})
print(f4)

# 元素必须可哈希(int、str、tuple 可以,list、dict、set 不行)
# f5 = frozenset([[1, 2]])  # TypeError: unhashable type: 'list'
f6 = frozenset({(1, 2), (3, 4)})
print(f6)  # frozenset({(1, 2), (3, 4)})

# 只读操作都保留:in、len、遍历、issubset、isdisjoint 等
fs = frozenset({1, 2, 3})
print(2 in fs)  # True
print(len(fs))  # 3
print(fs.issubset({1, 2, 3, 4}))    # True  判断子集
print(fs.isdisjoint({9}))  # True   判断两个集合是否"不相交"
for f in fs:
    print(f)


# 集合运算:返回新对象,原对象不变
# 运算符和 set 一样,但结果类型由左操作数决定
a = frozenset({1, 2, 3})
b = {3, 4}
print(a | b)     # frozenset({1, 2, 3, 4})   左是 frozenset -> 结果 frozenset
print(b | a)     # {1, 2, 3, 4}              左是 set -> 结果 set
print(a & b)     # frozenset({3})
print(a - b)     # frozenset({1, 2})
print(a ^ b)     # frozenset({1, 2, 4})

# 与 set 互转
s  = {1, 2, 3}
fs = frozenset(s)      # set -> frozenset
print(fs)           # frozenset({1, 2, 3})
s2 = set(fs)           # frozenset -> set(得到可修改副本)
print(s2)  # {1, 2, 3}

