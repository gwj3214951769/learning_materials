import sys

# 1.导入模块时，都会去哪里找
# sys.path

# 2.sys.argv，运行脚本时传入的参数（空格分割）
# print(sys.argv)  # ['D:\\py1\\pythonLearning\\learning\\内置模块sys.py']

# python D:\py1\pythonLearning\learning\内置模块sys.py www.baidu.com
# 下载： www.baidu.com
url = sys.argv[1]
print("下载：", url)

# sys.version是一个字符串，它包含了当前 Python解释器的版本信息。这个信息包括了 Python 的版本号、编译日期、编译时的平台标识符等
# print(sys.version) # 3.10.4 (tags/v3.10.4:9d38120, Mar 23 2022, 23:13:41) [MSC v.1929 64 bit (AMD64)]

# 用于表示当前Python解释器的版本号。这个命名元组包含了几个字段，分别表示 Python 版本的主版本号、次版本号、修订号（如果存在的话）、发布级别（如 final、candidate、alpha、beta 等）以及序列号（对于预发布版本可能是有用的，但对于最终版本通常是 0）。
# print(sys.version_info)  # sys.version_info(major=3, minor=10, micro=4, releaselevel='final', serial=0)
# print(sys.version_info[0])  # 3
# print(sys.version_info.major)  # 3

