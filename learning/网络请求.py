import requests

# 异常的处理
# try:
#     res = requests.get('https://www.baidu.com', timeout=5)
#     print("成功", res)
# except Exception as e:
#     print("异常", e)



# def download(url):
#     try:
#         res = requests.get(url, timeout=5)
#         if res.status_code == 200:
#             return "成功"
#         return "失败"
#     except Exception as e:
#         return "异常"
#
#
# # text = input("请输入网址：").strip()
# text = "https://www.bilibili.com"
# # text = "https://www.pythonav.com"
# result = download(text)
# print(result)


# 请求重试
# def download(url):
#     for i in range(5):
#         try:
#             res = requests.get(url, timeout=5)
#             if res.status_code == 200:
#                 return "成功"
#             return "失败"
#         except Exception as e:
#             print("异常重试")
#             continue
#
#     return "异常"
#
# # text = input("请输入网址：").strip()
# # text = "https://www.bilibili.com"
# text = "https://www.pythonav.com"
# result = download(text)
# print(result)


import requests

def retry(func):
    def inner(*args, **kwargs):
        for i in range(5):
            try:
                ret = func(*args, **kwargs)
                return ret
            except Exception as e:
                continue
        return "异常"
    return inner

@retry
def download(url):
    res = requests.get(url, timeout=5)
    if res.status_code == 200:
        return "成功"
    return "失败"

# text = input("请输入网址：").strip()
# text = "https://www.bilibili.com"
text = "https://www.pythonav.com"
result = download(text)
print(result)