# 给你一个IP地址，请将IP地址中的每个十进制数字转成对应二进制
ip = "192.168.11.23"
str_list = []
data_list = ip.split(".")  # ["192","168","11","23"]
for item in data_list:
    # item=192 168  11  23
    item = int(item)
    bin_string = bin(item)
    # print(bin_string)
    bin_string = bin_string[2:]
    # print(bin_string)

    bin_8_str = bin_string.rjust(8, '0')   # 不满8位补0
    # print(bin_8_str)      # 8位二进制
    str_list.append(bin_8_str)

total_bin_str = "".join(str_list)
ret = int(total_bin_str, 2)
print(ret)   # 3232238359



# ret = "10".rjust(10,"*")
# print(ret)    # ********10

# ret = "-10".rjust(10,"*")
# print(ret)    # *******-10

# ret = "10".ljust(10,"*")
# print(ret)  # 10********


# 字符串左边填充0达到指定宽度
# ret = "10".zfill(10)
# print(ret)   # 0000000010
# ret = "ppm".zfill(10)
# print(ret)   # 0000000ppm

# 当指定的宽度小于字符串长度时
# num = "12345"
# print(num.zfill(4))  # 12345（没有填充，因为原始长度已经大于或等于指定宽度）

# 当字符串包含负号时
# num = "-42"
# print(num.zfill(5))  # -0042 （负号保持在最左边）


