# 1.打开文件
f = open(r"D:\py1\pythonLearning\learning\db.txt", mode='r', encoding="utf-8")

# # 2.读取文件（全部内容）
# content = f.read()
# print(content)

# # 2.读取文件（读取所有内容并换行分别放在列表中）
# data_list = f.readlines()
# print(data_list)

# 2.读取文件（逐行读取）
for line in f:
    line = line.strip()
    print(line)

# # 3.关闭文件
f.close()

