import configparser
import os
import sys

BASE_DIR = os.path.dirname(os.path.realpath(sys.argv[0]))
SETTINGS_PATH = os.path.join(BASE_DIR, 'new.ini')



def run():
    # 1.加载配置文件
    # 1.1 找到文件
    if not os.path.exists(SETTINGS_PATH):
        print("配置文件不存在")
        input("")
        return
    # 2.2 读取
    config_dict = {}
    config = configparser.ConfigParser()
    config.read(SETTINGS_PATH, encoding='utf-8')

    for k, v in config.items("server"):
        config_dict[k] = v

    # 2.根据配置编写代码
    print(config_dict)
    print(BASE_DIR)
    input("功能实现...")
    input("回车继续")


if __name__ == '__main__':
    run()
