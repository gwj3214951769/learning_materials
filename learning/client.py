import os
import sys

def run():
    base_dir = os.path.dirname(sys.argv[0])
    print(__file__)
    print(sys.argv[0])
    db_file_path = os.path.join(base_dir, "db.txt")
    with open(db_file_path, mode='r', encoding='utf-8') as f:
        print(f.read())

    user = input("用户名：")
    pwd = input("密码：")

    line = f"{user},{pwd}"
    print(line)

    input("回车继续")


if __name__ == '__main__':
    run()

