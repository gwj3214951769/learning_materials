"""
输入：用户名+密码（md5加密）
写入文件
    2023-11-11
        12-09.txt
        12-10.txt
    2023-11-12
        12-09.txt
        12-10.txt
"""
import hashlib
import os.path
from datetime import datetime

MD5_SALT = "asdfasdkfojlkjao9urpqoiwj;lkafjsdf"


def md5(data_str):
    obj = hashlib.md5(MD5_SALT.encode('utf-8'))
    obj.update(data_str.encode('utf-8'))
    return obj.hexdigest()


def gen_file_path():
    ctime = datetime.now()
    date_string = ctime.strftime("%Y-%m-%d")
    time_string = ctime.strftime("%H-%M")

    # 3.1 文件夹处理
    if not os.path.exists(date_string):
        os.makedirs(date_string)
    # 3.2 文件路径
    file_path = os.path.join(date_string, f"{time_string}.txt")
    return file_path


def run():
    # 1.输入用户名和密码
    user = input("用户名：")
    pwd = input("密码：")
    md5_pwd = md5(pwd)

    # 2.拼接
    line = f"{user},{md5_pwd}\n"

    # 3.创建路径+写入
    file_path = gen_file_path()
    with open(file_path, mode='a', encoding='utf-8') as f:
        f.write(line)


if __name__ == '__main__':
    run()
