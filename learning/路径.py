import os

# 获取当前项目的根目录
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
print(BASE_DIR)   # D:\py1\pythonLearning\learning

file_path = os.path.join(BASE_DIR, 'db.txt')
print(file_path)  # D:\py1\pythonLearning\learning\db.txt

file_path = os.path.join(BASE_DIR, 'files', '运维部.txt')
print(file_path)  # D:\py1\pythonLearning\learning\files\运维部.txt

