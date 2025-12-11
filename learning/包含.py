info = "中国移动通信"

v1 = info.__contains__("移动")
print(v1)  # 包含True，包含False

v2 = "移动" in info
print(v2)

f = open(r"db.txt", mode="r", encoding="utf-8")
for line in f:
    line = line.strip()
    # if "联通" in line:
    if line.__contains__("联通"):
        print(line)

f.close()
