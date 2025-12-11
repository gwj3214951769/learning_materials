import re

# re.findall，去整个文本中找所有符合正则条件的文本。
# text = "我的身份证130449197912038879,郭智的身份之是13044919991203887X阿斯顿发士大夫"
# res = re.findall('\d{17}[\dX]', text)
# print(res)  # ['130449197912038879', '13044919991203887X']

# text = "130449197912038879,郭智的身份之是13044919991203887X阿斯顿发士大夫"
# res = re.findall('^\d{17}[\dX]', text)
# print(res)  # ['130449197912038879']

# re.search，去整个文本去匹配，返回匹配成功的第一个
# text = "我的身份证130449197912038879,郭智的身份之是13044919991203887X阿斯顿发士大夫"
# match_object = re.search('\d{17}[\dX]', text)
# print(match_object.group()) # 130449197912038879
# span=(5, 23) 这表示匹配到的字符串在原字符串中的起始位置是索引5（从0开始计数），结束位置是索引23（不包括）。也就是说，匹配到的字符串长度是23-5=18个字符。
# print(match_object, match_object.start(), match_object.end()) # <re.Match object; span=(5, 23), match='130449197912038879'> 5 23


# re.match，从开始位置进行匹配，返回匹配成功的第一个Match对象，没有匹配成功返回None（自带^）
# text= "130449197912038879,郭智的身份之是13044919991203887X阿斯顿发士大夫"
# match_object = re.match('\d{17}[\dX]', text)
# print(match_object) # <re.Match object; span=(0, 18), match='130449197912038879'>
# if match_object:
#     print(match_object.group())  # 130449197912038879
# else:
#     print("失败")
# text = "郭智的身份之是13044919991203887X阿斯顿发士大夫"
# match_object = re.match('\d{17}[\dX]', text)
# print(match_object) # None

# re.split
# text = "武沛齐,123"
# data = re.split(r",", text)
# print(data)  # ['武沛齐', '123']

text = "武沛齐,123-999"
# data = re.split(r"[,-]", text)
# print(data)  # ['武沛齐', '123', '999']

# data = re.split((r",|"), text)
# print(data)  # ['', '武', '沛', '齐', '', '1', '2', '3', '-', '9', '9', '9', '']

# 包含分隔符
# data = re.split((r"(,|)"), text)
# print(data)  # ['', '', '武', '', '沛', '', '齐', ',', '', '', '1', '', '2', '', '3', '', '-', '', '9', '', '9', '', '9', '', '']

# data = re.split((r"|,"), text)
# print(data)    # ['', '武', '沛', '齐', '', '', '1', '2', '3', '-', '9', '9', '9', '']
# data = re.split((r"(|,)"), text)
# print(data)   # ['', '', '武', '', '沛', '', '齐', '', '', ',', '', '', '1', '', '2', '', '3', '', '-', '', '9', '', '9', '', '9', '', '']

# group() 方法
# group(0) 或 group()（不带参数）返回整个匹配的字符串。
# group(n) 返回第 n 个捕获组（子组）匹配的字符串，其中 n 是一个从1开始的索引。
# 如果正则表达式中没有定义捕获组，那么 group(0) 将返回整个匹配的字符串，而 group(n)（n > 0）将引发 IndexError。

# groups() 方法
# groups() 返回一个包含所有捕获组匹配结果的元组。如果没有捕获组，则返回空元组。
# 每个捕获组的匹配结果按顺序作为元组的一个元素。
# ____________________________________________
# import re
# # price = "￥5499"
# # ret = re.findall(r"￥(\d+)",price)
# # print(ret)  # ['5499']
# # text = "已有2人评价"
# # ret = re.findall(r"已有(\d+)人评价",text)
# # print(ret)  # ['2']


