# json：本质上是一个特定结构的字符串。
# 意义：打通不同编程语言之间进行相互通信时的数据格式问题。

# 序列化（Python数据类型 -> JSON格式字符串） 【网站，给别人提供信息】
# info = {"code": 1000, "message": "success", "num": [11,22,33]}
# import json
# data_string = json.dumps(info)
# print(data_string, type(data_string))   # {"code": 1000, "message": "success", "num": [11, 22, 33]} <class 'str'>


# 反序列化（JSON格式字符串->Python数据类型）【爬虫，网络获取其他用户信息】
# data_string = '{"code": 1000, "message": "success", "num": [11, 22, 33]}'
# import json
# data_dict = json.loads(data_string)
# print(data_dict, type(data_dict))   # {'code': 1000, 'message': 'success', 'num': [11, 22, 33]} <class 'dict'>
# print(data_dict["num"])   # [11, 22, 33]


# 中文序列化  ensure_ascii=False  （ensure_ascii：如果为 False，则非 ASCII字符将被原样输出，而不是转义为 \uXXXX形式的Unicode转义序列）
# info = {"code": 1000, "message": "成功", "num": [11, 22, 33]}
# # print(info)  # {'code': 1000, 'message': '成功', 'num': [11, 22, 33]}
# import json
# ret = json.dumps(info)
# print(ret)  #  {"code": 1000, "message": "\u6210\u529f", "num": [11, 22, 33]}
# ret = json.dumps(info,ensure_ascii=False)
# print(ret)  # {"code": 1000, "message": "成功", "num": [11, 22, 33]}

# print(type("\u6210\u529f"))  # <class 'str'>
# for i in "\u6210\u529f":
#     print(i)
# 成
# 功

# Python支持序列化类型
"""
+-------------------+---------------+
| Python            | JSON          |
+===================+===============+
| dict              | object        |
+-------------------+---------------+
| list, tuple       | array         |
+-------------------+---------------+
| str               | string        |
+-------------------+---------------+
| int, float        | number        |
+-------------------+---------------+
| True              | true          |
+-------------------+---------------+
| False             | false         |
+-------------------+---------------+
| None              | null          |
+-------------------+---------------+
"""
# import json
# print(json.dumps({"k1": 123, "k2": 456}))  # {"k1": 123, "k2": 456}
# print(json.dumps({'k1': 123, 'k2': 456}))  # {"k1": 123, "k2": 456}
# print(json.dumps([11, 22, 33]))            # [11, 22, 33]
# print(json.dumps((11, 22, 33)))            # [11, 22, 33]
# print(json.dumps(11797997))                # 11797997
# print(json.dumps(78.789))                  # 78.789
# print(json.dumps(True))                    # true
# print(json.dumps(False))                   # false
# print(json.dumps(None))                    # null
# print(json.dumps('wqeqfwefwewfe'))         # "wqeqfwefwewfe"
# print(json.dumps("wqeqfwefwewfe"))         # "wqeqfwefwewfe"
# print(json.dumps( ([([([(True, False, None, 'wsq23ewfff', {'a': 12, 'b': 1}, 18, 2.1)])])]) ) )  # [[[[true, false, null, "wsq23ewfff", {"a": 12, "b": 1}, 18, 2.1]]]]
# print(json.dumps( ([([([(True, False, None, 'wsq23ewfff', {'a': 12, 'b': 1}, 18, 2.1)],)],)],) ) )  # [[[[[[[true, false, null, "wsq23ewfff", {"a": 12, "b": 1}, 18, 2.1]]]]]]]
# ___________________________________________________________________________________________
# import requests
# import json
#
# res = requests.get(
#     url="https://movie.douban.com/j/search_subjects?type=movie&tag=%E7%83%AD%E9%97%A8&sort=recommend&page_limit=20&page_start=20",
#     headers={
#         "user-agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/103.0.0.0 Safari/537.36"
#     }
# )
# # print(res.text)
# # 反序列化，将json字符串转换成Python的数据类型
# data_dict = json.loads(res.text)
# for row in data_dict['subjects']:
#     print(f"电影：{row['title']}  评分：{row['rate']}  网址：{row['url']}")


# import json
# import requests
# res = requests.get(
#     url="https://api.luffycity.com/api/v1/course/vip-card/update-plan/?limit=12&offset=0",
#     headers={
#         "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36 Edg/131.0.0.0",
#
#     }
#
# )
# # print(res.text)
# data_dict = json.loads(res.text)
# # print(data_dict)
# for row in data_dict["data"]["result"]:
#     print(row["name"], row["hours"], row["count"], row["teacher"]["name"], row["teacher"]["brief"])

# -----------------------------------------------------------------------------------------------
# 文件
# 序列化写入文件 json.dump()  序列化并写入文件
# import json
# info = {"code": 1000, "message": "成功", "num": [11, 22, 33]}
# with open("info.json", mode='w', encoding="utf-8") as f:
#     json.dump(info, f, ensure_ascii=False)

# 反序列化读取文件 json.load()  获取文件内容并反序列化
# import json
# with open("info.json", mode='r', encoding="utf-8") as f:
#     data_dict = json.load(f)
#     print(data_dict, type(data_dict))  # {'code': 1000, 'message': '成功', 'num': [11, 22, 33]} <class 'dict'>

# _________________________________________________________________

# 缩进查看 indent
# import json
#
# info = {"code": 1000, "message": "成功", "num": [11, 22, 33]}
#
# res = json.dumps(info,ensure_ascii=False,indent=4)  # 4个空格缩进
# print(res)
# """
# {
#     "code": 1000,
#     "message": "成功",
#     "num": [
#         11,
#         22,
#         33
#     ]
# }
# """
# with open("info.json", mode='w', encoding="utf-8") as f:
#     json.dump(info, f,ensure_ascii=False,indent=4)   # 4个空格缩进

# ----------------------------------------------------------

import json
from datetime import datetime
from json import JSONEncoder


class Info:
    def __init__(self, size, count):
        self.size = size
        self.count = count


data_list = [
    {"name": "张开", "age": 19, "ctime": datetime.now(), "info": Info(100, 200)},
    {"name": '张磊', "age": 20, "ctime": datetime.now(), "info": Info(300, 400)},
]


class MyJSONEncoder(JSONEncoder):

    def default(self, o):
        # 判断o类型并进行相应处理
        # print(o,type(o))
        if type(o) == datetime:
            return o.strftime("%Y-%m-%d")
        elif type(o) == Info:
            return f"{o.count}-{o.size}"
        return super().default(o)

ret = json.dumps(data_list, ensure_ascii=False, cls=MyJSONEncoder)   #cls默认为cls=JSONEncoder
print(ret)
# ----------------------------------------------------------------------------
# 反序列化 json.loads() 不是json格式会报错
# v1 = '{"company":"联通","status":False,"num":(11,22,33),"city":None}'  # 不是json格式的字符串
# ret = eval(v1)  # 转化成python代码
# print(ret, type(ret))  # {'company': '联通', 'status': False, 'num': (11, 22, 33), 'city': None} <class 'dict'>