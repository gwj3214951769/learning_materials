import os

# 获取当前工作目录的绝对路径
# print(os.getcwd())  # D:\py1\pythonLearning\learning

# 路径的拼接
# path = os.path.join("db", "demo", 'xxx.txt')
# print(path)  # db\demo\xxx.txt  Windows  (db/demo/xxx.txt   Unix/Linux/Mac)

# 路径的上级目录
# result = os.path.dirname(path)
# print(result)  # db\demo

# 文件的绝对路径（当前运行脚本的根目录再拼接文件 不会检查指定的文件是否实际存在。它仅仅计算路径。）
# path = os.path.abspath("db.txt")  # 存在文件
# print(path)  # D:\py1\pythonLearning\learning\db.txt

# path = os.path.abspath("xxxxxxxxx.txt")  # 不存在文件
# print(path)  # D:\py1\pythonLearning\learning\xxxxxxxxx.txt

# print(__file__)  # 当前执行的脚本文件的路径(输出的路径可能是绝对路径也可能是相对路径)
# abs_path = os.path.abspath(__file__)  # 必定是绝对路径
# print(abs_path)  # D:\py1\pythonLearning\learning\内置模块os.py

# os.realpath(path) 返回path的绝对路径，并解析所有符号链接，返回实际指向的路径


# 文件的相对路径
# rel_path = os.path.relpath(__file__)   # 默认start为当前运行脚本的根目录（ start=os.getcwd()）
# print(rel_path)  # 内置模块os.py

#   D:\py1\pythonLearning\learning\files\file.py   文件路径（r"files\file.py"）
#   D:\py1\pythonLearning\learning\py1\learning\learning\p    start（r'py1\learning\learning\p）
# # D:\py1\pythonLearning\learning（当前运行脚本的根目录）
# rel_path = os.path.relpath(r"files\file.py",start=r'py1\learning\learning\p')
# print(rel_path)  # ..\..\..\..\files\file.py

# rel_path = os.path.relpath(r"D:py1\learning\learning\p\files\file.py",start=r'D:py1\learning')
# print(rel_path)  # learning\p\files\file.py

# ——————————————————————————————————————————————————————————————————————————————
# 绝对路径读取文件 【绝对路径】【推荐】
# import os
# BASE_DIR = os.path.dirname(os.path.abspath(__file__))
# file_path = os.path.join(BASE_DIR, 'db.txt')
# with open(file_path, mode='r', encoding='utf-8') as f:
#     data = f.read()
#     print(data)

# 相对路径读取文件【当前所在目录有关系】 (必须进入文件所在目录才能执行成功)
# with open("db.txt", mode='r', encoding='utf-8') as f:
#     data = f.read()
#     print(data)


# _____________________________________________________
# 判断路径是否存在（不管文件或文件夹） os.path.exists("路径")  ->  True/False

# user = input("用户名:")
# file_path = os.path.join("files", "db.txt")
# # 判断文件夹是否存在？
# if os.path.exists(os.path.dirname(file_path)):
#     with open(file_path, mode='a', encoding='utf-8') as f:
#         f.write(f"{user}\n")
# else:
#     print("路径不存在")

# file_path = os.path.join("files", 'db.txt')
# if os.path.exists(file_path):
#     with open(file_path, mode='r', encoding='utf-8') as f:
#         data = f.read()
#         print(data)
# else:
#     print("文件不存在")

#__________________________________________________

# 创建文件夹（文件夹不存在）
# os.makedirs("xxx/xxxx/xxxx/")
# user = input("用户名:")
# file_path = os.path.join("files", "db.txt")
# folder_path = os.path.dirname(file_path)
# if not os.path.exists(folder_path):
#     os.makedirs(folder_path)
# with open(file_path, mode='a', encoding='utf-8') as f:
#     f.write(f"{user}\n")

#________________________________________________________
# import os.path
# import requests
# from datetime import datetime
# # pip install requests
# url_list = [
#     "https://www3.autoimg.cn/newsdfs/g30/M05/3C/5E/400x300_0_autohomecar__ChxknGRTwLSAP9MuAAA6hd6ZZDY038.jpg",
#     "https://www3.autoimg.cn/cubetopic/g27/M04/43/F9/400x300_0_autohomecar__ChxkmWRTWkaACfQbAADCg_L8aQM773.jpg"
# ]
# for url in url_list:
#     res = requests.get(url=url)
#     # 图片写入本地文件
#     date_string = datetime.now().strftime("%Y-%m-%d")
#     name = url.split("__")[-1]
#     if not os.path.exists(date_string):
#         os.makedirs(date_string)
#     file_path = os.path.join(date_string, name)
#     with open(file_path, mode='wb') as f:
#         f.write(res.content)

#_________________________________________________________________________
# 如果是一个存在的目录，则返回 True；如果不存在，或者不是一个目录（比如是一个文件），则返回 False。
# print(os.path.isdir('xxx.py'))  # False
# print(os.path.isdir('files'))   # True
# print(os.path.isdir('utils\db\sql')) # False
# print(os.path.isdir(r'utils\test'))  # True

# 如果是一个存在的文件，则返回 True；如果不存在，或者不是一个文件（比如是一个目录），则返回 False。
# print(os.path.isfile(r'utils\test\sql')) # False
# print(os.path.isfile(r'utils\test\a.py')) # True
# print(os.path.isfile(r'utils\test'))  # False

# os.remove("文件路径")  # 删除文件
#______________________________________________
import shutil
# shutil.rmtree("文件夹的路径")  # 删除文件夹

# 查看目录下的文件或文件夹【一级目录】
# name_list = os.listdir("路径")
# print(os.listdir(r"D:\py1"))
# print(os.listdir(r"E:\python 3.10.4"))
# import os.path
# folder_path = os.path.join("2025-03-13")
# name_list = os.listdir(folder_path)
# for name in name_list:
#     inner_path = os.path.join(folder_path,name)
#     if os.path.isdir(inner_path):
#         print(os.listdir(inner_path))
#     else:
#         print(inner_path)

# 查看目录下的文件或文件夹【多级目录】
# os.walk("路径")
folder_path = os.path.join("2025-03-13")
# print(os.walk(folder_path))  # <generator object _walk at 0x0000026F2BF34970>
# for item in os.walk(folder_path):
    # print(item)
    # ('2025-03-13', ['xx'], ['ChxkmWRTWkaACfQbAADCg_L8aQM773.jpg', 'ChxknGRTwLSAP9MuAAA6hd6ZZDY038.jpg'])
    # ('2025-03-13\\db', [], ['m.py', 'ppp.txt'])
    # ('2025-03-13\\xx', [], ['1.txt', '2.txt'])

# for base_dir, folder_list, file_list in os.walk(folder_path):
#     for name in file_list:
#         file_path = os.path.join(base_dir,name)
#         print(file_path)
        # 2025-03-13\ChxkmWRTWkaACfQbAADCg_L8aQM773.jpg
        # 2025-03-13\ChxknGRTwLSAP9MuAAA6hd6ZZDY038.jpg
        # 2025-03-13\db\m.py
        # 2025-03-13\db\ppp.txt
        # 2025-03-13\xx\1.txt
        # 2025-03-13\xx\2.txt


# ________________________________________________________________________
# 将路径中的波浪号（~）扩展为用户的主目录路径
# print(os.path.expanduser(r'~'))  # C:\Users\ASUS
# print(os.path.expanduser('~\jjk\lkjk\p.txt'))  # C:\Users\ASUS\jjk\lkjk\p.txt
