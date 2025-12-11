# md5加密
# import hashlib
# data = "中国联通"
# obj = hashlib.md5()
# obj.update( data.encode('utf-8')  )
# ret = obj.hexdigest()
# print(ret) # 密文 6a883ea3dac8ff60006aad7da941e2d7


# 加密+加盐（加入一些更加随机的字符串）
# import hashlib
# data = "admin"
# obj = hashlib.md5("asdf9uknjakndf9u7jkla;sdkjf".encode('utf-8'))
# obj.update(data.encode('utf-8'))
# ret = obj.hexdigest()
# print(ret)  # 密文  b249952aab3d4d87a9bd9507dfa6f24e


# 用户注册
# import hashlib
#
# # 1.用户输入
# user = input("用户名：")
# pwd = input("密码：")
#
# # 2.加密
# obj = hashlib.md5("asdf9uknjakndf9u7jkla;sdkjf".encode('utf-8'))
# obj.update(pwd.encode('utf-8'))
# encrypt_pwd = obj.hexdigest()
#
# # 3.写入文件
# with open("user.txt",mode='a',encoding='utf-8') as f:
#     f.write(f"{user},{encrypt_pwd}\n")



# # 用户登录
# import hashlib
#
# # 1.用户输入
# user = input("用户名：")
# pwd = input("密码：")
#
# # 2.加密
# obj = hashlib.md5("asdf9uknjakndf9u7jkla;sdkjf".encode('utf-8'))
# obj.update(pwd.encode('utf-8'))
# encrypt_pwd = obj.hexdigest()
#
# # 3.读取文件 + 进行密文的比较（简单）
# is_success = False
# with open('user.txt', mode='r', encoding='utf-8') as f:
#     for line in f:
#         line = line.strip()
#         if not line:
#             continue
#         old_user, old_pwd = line.split(",")
#         if old_user == user and old_pwd == encrypt_pwd:
#             is_success = True
#             break
# if is_success:
#     print("登录成功")
# else:
#     print("登录失败")


# import hashlib
# # 1.用户输入
# user = input("用户名：")
# pwd = input("密码：")
#
# # 2.加密
# obj = hashlib.md5("asdf9uknjakndf9u7jkla;sdkjf".encode('utf-8'))
# obj.update(pwd.encode('utf-8'))
# encrypt_pwd = obj.hexdigest()
#
# # 3.读取文件 + 构造用户字典
# user_dict = {}
# with open('user.txt', mode='r', encoding='utf-8') as f:
#     for line in f:
#         line = line.strip()
#         if not line:
#             continue
#         old_user, old_pwd = line.split(",")
#         user_dict[old_user] = old_pwd
#
# # 4.比较
# db_pwd = user_dict.get(user)
# if db_pwd == encrypt_pwd:
#     print("登录成功")
# else:
#     print("登录失败")

# ---------------------------------------------------------------
import hashlib

SALT = "asdf9uknjakndf9u7jkla;sdkjf"


def md5(data_string):
    obj = hashlib.md5(SALT.encode('utf-8'))
    obj.update(data_string.encode('utf-8'))
    return obj.hexdigest()


def get_user_info():
    user_dict = {}
    with open('user.txt', mode='r', encoding='utf-8') as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            old_user, old_pwd = line.split(",")
            user_dict[old_user] = old_pwd
    return user_dict


def run():
    # 1.用户输入
    user = input("用户名：")
    pwd = input("密码：")

    # 2.加密
    encrypt_pwd = md5(pwd)

    # 3.读取文件 + 构造用户字典
    user_dict = get_user_info()

    # 4.比较
    db_pwd = user_dict.get(user)
    if db_pwd == encrypt_pwd:
        print("登录成功")
    else:
        print("登录失败")


if __name__ == '__main__':
    run()