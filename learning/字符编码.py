# 写文件
# name = "王战山"
# data = name.encode('utf-8')
# print(data, len(data))  # b'\xe7\x8e\x8b\xe6\x88\x98\xe5\xb1\xb1' 9
# data = name.encode('gbk')
# print(data,len(data))   # b'\xcd\xf5\xd5\xbd\xc9\xbd' 6
# 1.打开文件
# f = open("./db1.txt", mode="wb")
#
# # 2.写入内容
# f.write(data)
#
# # 3.关闭文件
# f.close()


# 1.打开文件
# - 关于路径  相对路径-当前运行的代码文件；绝对路径-直接路径。
# - 打开模式   append+字节（压缩）  a特点：文件不存在则创建文件 + 文件尾部追加
# f = open("./db1.txt", mode="rb")
# content = f.read()
# # print(content)  # b'\xcd\xf5\xd5\xbd\xc9\xbd'
# f.close()
# print(content, len(content))  # b'\xcd\xf5\xd5\xbd\xc9\xbd' 6
# # 字节转换回字符串
# data_string = content.decode('utf-8')
# print(data_string)   # 王战山

# name = "王战山"
# f = open("db1.txt", "w", encoding="utf-8")
# f.write(name)
# f.close()
#
# # 写时是以utf-8编码写入的，读的时候，也应该是utf-8
# f = open("db1.txt", "r", encoding="utf-8")
# content1 = f.read()
# f.close()
# print(content1)   # 王战山


# f = open('./db1.txt',mode='r', encoding='gbk')
# content2 = f.read()   # UnicodeDecodeError: 'gbk' codec can't decode byte 0xb1 in position 8: incomplete multibyte sequence
# f.close()


# 字符编码
"""
中文：
    gbk 2个字节表示一个普通的中文
    utf-8 3个字节表示一个普通的中文
Unicode：4个字节存储一个字符（统一都是）
"""

