# 案例：读取某个目录下的所有文件，把mp4为后缀的文件输出。
import os

# 获取某个目录下的所有文件  加r后面的不需要转译
data_list = os.listdir(r"D:\py资料")
# print(data_list)
for file_name in data_list:
    # print(file_name)
    part_list = file_name.rsplit(".", maxsplit=1)
    ext = part_list[-1]
    if ext.lower() == "mp4":
        print(file_name)

