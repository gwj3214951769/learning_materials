f = open("new.txt", mode='r', encoding='utf-8')
data_list = f.readlines()
f.close()

for line in data_list:
    line = line.strip()
    if line == "":
        continue
    else:
        # print(line)  # "root,123,root@xx.com"
        res = line.replace(",", "|")
        #item_list = line.split(",")
        item_list = res.split("|") # ["root","123","root@xx.com"]
        # print(f"邮箱地址是：{item_list[-1]}")
        print(f"姓名：{item_list[0]},年龄:{item_list[1]},邮箱地址是：{item_list[-1]}")