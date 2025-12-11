import json
import requests


res = requests.get(
    url="http://num.10010.com/NumApp/NumberCenter/qryNum?callback=jsonp_queryMoreNums&provinceCode=11&cityCode=110&advancePayLower=0&sortType=1&goodsNet=4&searchCategory=3&qryType=02&channel=B2C&numNet=186&groupKey=53271060&judgeType=1"
)

content = res.text
# print(content)

# 字符串处理
# 法一
# result = content.strip("jsonp_queryMoreNums(").strip(")")
# # print(result)
# data_dict = json.loads(result)
# print(data_dict)

# 法二
def jsonp_queryMoreNums(data_dict):
    # print(data_dict)
    return data_dict
# eval，将一段字符串当做python代码进行编译执行。
# eval(jsonp_queryMoreNums({}))
result = eval(content)
print(result, type(result))     #   <class 'dict'>
