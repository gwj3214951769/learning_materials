import sys
import os
# import b
base_dir = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
# print(base_dir)
sys.path.append(base_dir)
from files import file
# 相对导入
from . import b
from ..db import sql
print(__name__)   # 当运行当前py文件时值为__main__ 如果当前模块被导入则为模块的名字utils.test.a
# for item in sys.path:
#     print(item)
