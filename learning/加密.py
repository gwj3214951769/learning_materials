# import hashlib
# obj = hashlib.md5()
# obj.update("联通".encode('utf-8'))
# encrypt = obj.digest()  # 密文
# print(encrypt)  # b"\x86\x04'\x06\x94\x83}\x14\xd8\\\xa6\xdb\x18,su"
# encrypt = obj.hexdigest() # 密文
# print(encrypt)   # 8604270694837d14d85ca6db182c7375

# 实现注册
# user = input("用户名：")
# pwd = input("密码：")
#
# import hashlib
#
# obj = hashlib.md5()
#
# obj.update(pwd.encode('utf-8'))
#
# encrypt = obj.hexdigest()  # 密文
#
# line = f"{user},{encrypt}\n"
#
# with open("db.txt", mode='a', encoding='utf-8') as f:
#     f.write(line)


import hashlib
def md5(data_string):
    obj = hashlib.md5()
    obj.update(data_string.encode('utf-8'))
    return obj.hexdigest()  # 密文

user = input("用户名：")
pwd = input("密码：")
encrypt = md5(pwd)
line = f"{user},{encrypt}\n"
with open("db.txt", mode='a', encoding='utf-8') as f:
    f.write(line)