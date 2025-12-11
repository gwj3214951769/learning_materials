name = "中国联通"     # unicode
byte_data = name.encode('utf-8')   # byte
print(len(byte_data))  # 12
print(byte_data, type(byte_data)) # b'\xe4\xb8\xad\xe5\x9b\xbd\xe8\x81\x94\xe9\x80\x9a'  <class 'bytes'>
result = []
for item in byte_data:
    # print(item, type(item))  # 十进制数字
    # 1.转换成十六进制  "0x12"
    # 2.去除0x
    hex_str = hex(item)[2:]
    # print(type(s))   # <class 'str'>
    # 3.不满2位，则前面补0
    hex_2_str = hex_str.rjust(2,'0')
    result.append(hex_2_str)
str_str = ''.join(result)
print(str_str)

# 优化
name = "中国联通"
result = "".join([hex(item)[2:].rjust(2, "0") for item in name.encode('utf-8')])
print(result)