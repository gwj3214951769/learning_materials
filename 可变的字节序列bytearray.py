# bytearray —— 可变的字节序列 元素是 0–255 的整数,支持列表式增删改,适合当可变缓冲区。

# 构造
by = bytearray()                    # bytearray(b'')   空
print(by)
by2 = bytearray(5)                   # bytearray(b'\x00'*5)  5 个 0 字节
print(by2)      # bytearray(b'\x00\x00\x00\x00\x00')
by3 = bytearray([0, 1, 2, 255])         # 从 int 列表(必须 0-255)
print(by3)     # bytearray(b'\x00\x01\x02\xff')
by4 = bytearray(b"abc")              # 从 bytes
print(by4)    # bytearray(b'abc')
by5 = bytearray("你好", "utf-8")      # 从 str + 编码
print(by5)    # bytearray(b'\xe4\xbd\xa0\xe5\xa5\xbd')
by6 = bytearray(range(3))            # 从可迭代
print(by6)   # bytearray(b'\x00\x01\x02')
# 注意:构造 int 时是长度,构造列表时是内容:
by7 = bytearray(3)          # b'\x00\x00\x00'   长度 3
print(by7)      # bytearray(b'\x00\x00\x00')
by8 = bytearray([3])        # b'\x03'           单个字节 3
print(by8)     # bytearray(b'\x03')

# 增删改
ba = bytearray(b"hello")

# 改单个字节
ba[0] = ord('H')          # bytearray(b'Hello')
print(ba)
ba[-1] = 33               # bytearray(b'Hell!')
print(ba)

# 追加
ba.append(33)             # 追加 1 字节
print(ba)        # bytearray(b'Hell!!')
ba.extend(b"??")          # 追加多字节
print(ba)        # bytearray(b'Hell!!??')
ba += b"!"                # 原地扩展,等价 extend
print(ba)      # bytearray(b'Hell!!??!')

# 插入 / 删除
ba.insert(0, ord('>'))    # 在开头插一个字节
print(ba)      # bytearray(b'>Hell!!??!')
del ba[0]                 # 删一个字节
print(ba)      # bytearray(b'Hell!!??!')
ba2 = ba.pop()                  # 弹出并返回最后一个字节(返回 int)
print(ba, ba2)   # bytearray(b'Hell!!??') 33
ba.remove(33)             # 删除第一个值为 33 的字节
print(ba)          # bytearray(b'Hell!??')

# 清空 / 反转
ba.reverse()              # 原地反转
print(ba)         # bytearray(b'??!lleH')
ba.clear()                # 清空
print(ba)        # bytearray(b'')
print(ord('?'))   # 63

# 切片赋值(可长度不等)
ba = bytearray(b"abcdef")
ba[1:3] = b"XYZ"          # 3 字节替换 2 字节,允许
print(ba)                 # bytearray(b'aXYZdef')

ba[0:0] = b"__"           # 在开头插入
print(ba)                 # bytearray(b'__aXYZdef')

ba[1:4] = b""             # 删除切片
print(ba)                 # bytearray(b'_YZdef')

# 查找 / 替换 / 判断
ba = bytearray(b"hello world")
ba.find(b"world")         # 6
ba.index(b"o")            # 4
ba.count(b"l")            # 3
ba2 = ba.replace(b"l", b"L")    # 返回新 bytearray(不改原对象!)
print(ba2, ba)  # bytearray(b'heLLo worLd') bytearray(b'hello world')
ba.startswith(b"he")      # True
ba.endswith(b"ld")        # True
# ba.upper()  ba.lower()             # 返回新对象
print(ba.upper())    # bytearray(b'HELLO WORLD')
print(ba.lower())    # bytearray(b'hello world')
# 注意 replace、upper、strip 等返回新对象,不是原地改;要原地改需重新赋值或切片赋值。

# hex 转换
ba = bytearray.fromhex("48656c6c6f")    # bytearray(b'Hello')
print(ba)
ba2 = bytearray(b"Hello").hex()          # 48656c6c6f
print(ba2)

# memoryview:零拷贝视图
ba = bytearray(b"abcdef")
mv = memoryview(ba)
mv[0] = ord('A')          # 通过视图改,原 bytearray 也变
print(ba, mv)                 # bytearray(b'Abcdef') <memory at 0x00000206B9230280>

# 切片视图不拷贝
sub = mv[2:4]             # 视图,不是新字节串
print(sub)      # <memory at 0x0000024C91030580>
sub[0] = ord('C')
print(ba)                 # bytearray(b'AbCdef')
# 处理大缓冲区时用 memoryview 避免拷贝。