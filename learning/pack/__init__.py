# py2的包：内部必须有一个 __init__.py
# py3的包：无限制
from . import o
print("Hello world")
print(__file__)
print(__package__)  # 运行该脚本时为None 包被导入时主程序运行时为包的名字pack
