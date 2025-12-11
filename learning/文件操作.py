# ------------------------ 写文件 --------------------------
# w模式覆盖写
# f = open('a.txt', mode='w', encoding='utf-8')
# f.write('张开wang\n')
# f.write('张开wang\n')
# f.write('张开wang\n')
# f.close()

# a模式追加写
# f = open('a.txt', mode='a', encoding='utf-8')
# f.write('王\n')
# f.write('王\n')
# f.write('王\n')
# f.close()

# 写模式特点：
# 如果要写入的文件不存在，Python会先创建文件，然后打开再往里写内容
# 如果要写入的文件所在的路径，不存在，就会报错，写模式直管文件不存在，它先创建在写入，但文件夹写模式就不管了，需要我们手动的去检查下这个文件所在的路径是否存在


# import requests
#
# res = requests.get(url='https://video.pearvideo.com/mp4/short/20241214/cont-1797596-16042162-hd.mp4')
#
# print(res.status_code)  # 200
# # print(res.encoding)  # None 视频是二进制所以没有
# print(res.headers)  # 请求响应头
# # print(res.content)  # 视频元数据
# # 视频总大小（字节）
# file_size = int(res.headers['Content-Length'])
#
# downloaded_size = 0
# file_object = open('./files/xxx.mp4', mode='wb')
# # 分块读取下载的视频文件（最多一次读128字节），并逐一写入到文件中。len(chunk)表示实际读取到每块的视频文件大小。
# for chunk in res.iter_content(128):
#     downloaded_size += len(chunk)
#     file_object.write(chunk)
#     file_object.flush()  # 将内存数据刷到磁盘上
#     message = "视频总大小为：{}字节，已下载{}字节".format(file_size, downloaded_size)
#     print(message)
#
# file_object.close()
# res.close()  # 关闭请求

# 如果是图片、音频、视频这类二进制类型的文件，我们都直接使用wb、ab的模式打开文件写入。
# 注意，如果是二进制写入模式打开的文件，千万不要指定encoding参数，包括读和写都适用这个规则。
# 注意，如果非二进制模式打开的文件，务必要指定encoding参数，包括读和写都适用这个规则。


# ---------------------- 读文件 -------------------------

# f = open('a.txt', 'r', encoding='utf-8')
# data = f.read()  # 读取文件所有内容，用的不多，如果有用到，就通常指定读取大小
# data = f.read(5)    # 读取5个字符
# print(data)

# data = f.readline()  # 读一行（换行符也会读到）
# print(data)   # 张开wang

# 以列表的形式读取所有的行，每一行就是列表的一个元素。用的不多
# data = f.readlines()
# print(data)    # ['张开wang\n', '张开wang\n', '张开wang\n', '王\n', '王\n', '王\n']

# 移动光标到指定字节位置后面，注意中文的话，则要根据字符编码来计算seek的位置（不要用seek）
# f.seek(3)
# print(f.tell())  # 3 返回此时光标的位置
# print(f.read())  # 光标位置开始读

# 如果是for循环，直接循环文件句柄f，这样默认是循环一次读一行
# for line in f:
#     print(line)

# f.close()


# 读写练习
# rf = open('./files/xxx.mp4', mode='rb')
# wf = open('./files/y.mp4', mode='wb')
#
# for chunk in rf:
#     # print(chunk, len(chunk))
#     wf.write(chunk)
#
# rf.close()
# wf.close()


# with语句
# f = open('a.txt', 'r', encoding='utf-8')
# f.close()

# with open('a.txt', 'r', encoding='utf-8') as f:
#     for line in f:
#         print(line)


# with open('./files/xxx.mp4', mode='rb') as rf, open('./files/y.mp4', mode='wb') as wf:
#     for chunk in rf:
#         # print(chunk, len(chunk))
#         wf.write(chunk)


# with open('./files/xxx.mp4', mode='rb') as rf:
#     with open('./files/y.mp4', mode='wb') as wf:
#         for chunk in rf:
#             # print(chunk, len(chunk))
#             wf.write(chunk)


# 拉链函数
# title = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j']
# values = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
# print(zip(title, values))  # <zip object at 0x000001AD335B4500>
# print(list(zip(title, values)))  # [('a', 1), ('b', 2), ('c', 3), ('d', 4), ('e', 5), ('f', 6), ('g', 7), ('h', 8), ('i', 9), ('j', 10)]
# print(dict(zip(title, values)))  # {'a': 1, 'b': 2, 'c': 3, 'd': 4, 'e': 5, 'f': 6, 'g': 7, 'h': 8, 'i': 9, 'j': 10}


# import hashlib
# md5 = hashlib.md5()
# f = open(r'./mysql-5.7.31-winx64.zip', 'rb')
# for i in f:
#     md5.update(i)
# print(md5.hexdigest())    # b606d1dd2a0a2c06e7d9b9ffc7b4dc94


# f = open(r'm\info.txt', mode='a',encoding='utf-8')
# # 不是写到了硬盘，而是写在缓冲区，系统会将缓冲区的内容刷到硬盘。
# f.write("武沛齐")
# f.flush()
# f.close()