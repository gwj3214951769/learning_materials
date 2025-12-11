"""
asdfghhk
"""
# import sys
# print(sys.path)  # 导入模块时，都是根据sys.path中的目录进行py文件的寻找。
# for item in sys.path:
#     print(item)
# sys.path.append(r'D:\py1\pythonLearning')


# os.path.abspath(__file__) 当前运行py文件的绝对路径
#os.path.dirname() 目录的上一级目录
# print(os.path.dirname(r'D:\py1\pythonLearning\learning\files\user.txt'))  # D:\py1\pythonLearning\learning\files
# print(os.path.abspath(__file__))  # D:\py1\pythonLearning\learning\模块导入.py
# base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
# sys.path.append(base_dir)
# print(base_dir)   #  D:\py1\pythonLearning


from utils.test import a
print(__file__)  # D:\py1\pythonLearning\learning\模块导入.py
print(__name__)  # __main__   当运行当前py文件时值为__main__
print(__doc__)   # 当前文件的顶部注释   asdfghhk



def run():
    pass
if __name__ == '__main__':
    run()
