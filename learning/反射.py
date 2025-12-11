from utils import helper
from utils import encrypt
from utils import db

def run1():
    message = db.show()
    print(message)

    password = '123'
    res = encrypt.md5(password)
    print(res)

    # 1.导入获得 -> 模块对象
    # from utils import helper
    #
    # 2.访问成员
    # helper.convert()
    # helper.gb_to_mb()

# 基于三个内置函数实现反射相关的功能：getattr、setattr、hasattr
# 反射，本质上就是通过字符的形式去操作对象/模块中的成员。
    # 1. getattr
    func = getattr(helper, "convert")  # helper.convert
    func()  # helper.convert()

    xx = getattr(helper, 'gb_to_mb') #  helper.gb_to_mb
    xx()    # helper.gb_to_mb()

    # 2. hasattr
    status = hasattr(helper, "convert")   # 判断helper中是否存在成员convert
    print(status)  # True
    # 3. setattr
    setattr(helper, "CITY", "北京")   # 在helper中设置（在内存中设置） 全局变量CITY = "北京"
    print(helper.CITY)     # 北京
    print(getattr(helper, "CITY"))  # 北京
    print(hasattr(helper, "CITY"))  # True

    setattr(helper, "get_info", lambda x: x + 100 )   # 设置函数get_info
    ret = helper.get_info(100)
    print(ret)  # 200

    new_func = getattr(helper, 'get_info')
    res = new_func(200)
    print(res)  # 300


import importlib
def run2():
    import settings
    for path_string in settings.MESSAGE_LIST:
        # print("utils.sms.send")
        md_path, func_name = path_string.rsplit(".", maxsplit=1)  # ["utils.sms","send"]

        md = importlib.import_module(md_path)

        # md = importlib.import_module("utils.sms")
        # from utils import sms as md # 字符串的形式导入 "utils.sms"

        func = getattr(md, func_name)  # md.send
        # md.send("xxxx")       # 字符串的形式    模块找到 "send" 【getattr】  -> 执行
        func("CPU报警了")

if __name__ == '__main__':
    # run1()
    run2()

