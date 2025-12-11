# 用户注册系统，提供用户输入姓名、年龄、邮箱，写入到文件中。
#
# name = input("姓名：")
# age = input("年龄：")
# email = input("邮箱：")
#
# line = f"{name},{age},{email}\n"
#
# # 写入到一个文件中
# f = open(r"new.txt", mode='a', encoding='utf-8')
# f.write(line)
# f.close()

# # 注册多个用户，输入Q或q则停止
# while True:
#     name = input("姓名：").strip()
#     if name.upper() == "Q":
#         break
#     age = input("年龄：").strip()
#     if age.upper() == "Q":
#         break
#     email = input("邮箱：").strip()
#     if email.upper() == "Q":
#         break
#
#     line = f"{name},{age},{email}\n"
#
#     # 写入到一个文件中
#     f = open(r"new.txt",mode='a',encoding='utf-8')
#     f.write(line)
#     f.close()


while True:
    while True:
        name = input("姓名：").strip()
        if name == "":
            print("姓名为空，请重新输入")
            continue
        else:
            break

    while True:
        age = input("年龄：").strip()
        if age == "":
            print("年龄为空，请重新输入")
            continue
        else:
            break

    while True:
        email = input("邮箱：").strip()
        if email == "":
            print("邮箱为空，请重新输入")
            continue
        else:
            break

    print(name, age, email)
    line = f"{name},{age},{email}\n"

    # 写入到一个文件中
    f = open(r"new.txt",mode='a',encoding='utf-8')
    f.write(line)
    f.close()
