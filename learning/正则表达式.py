text = "楼主太牛逼了，在15131255781线想要 s42662578@qq.com 和 xxxxx@live.com谢谢楼主，手机号也可15131255789，搞起来呀"

import re

# ret = re.findall(r'\d{11}', text)
# print(ret)  # ['15131255781', '15131255789']

# ret = re.findall(r'\w+@\w+\.\w+', text, flags=re.ASCII)
# print(ret)  # ['s42662578@qq.com', 'xxxxx@live.com']

# email = input("邮箱：")

# match 从开始位置进行匹配，返回匹配成功的第一个（用于从字符串的起始位置匹配一个模式。如果匹配成功，返回一个匹配对象（Match object）；否则返回None。）
# ret = re.match(r'^\w+@\w+.\w+$', email)
# print(ret)
# if ret:
#     print("格式合法")
# else:
#     print("格式错误")

# ______________________________________________________________________________
# 1.字符相关
# 固定文本
# import re
# text = "你好wupeiqi,阿斯顿发wupeiqasd 阿士大夫能接受的wupeiqiff"
# data_list = re.findall(r"wupeiqi", text)
# print(data_list)  #  ['wupeiqi', 'wupeiqi']

# 含有特定字符串 [] 匹配方括号内的任意一个字符
# . * + ? | $等：这些在正则表达式中具有特殊含义的字符，在方括号内都失去了它们的特殊含义，仅表示它们本身的字面意思。
# import re
# text = "你好wupeiqi,阿斯顿发wupeiqasd 阿士大夫能接受的wupeiqbiff"
# # wupeiqa   wupeiqb   wupeiqi
# data_list = re.findall(r"wupeiq[abi]", text)
# print(data_list)  # ['wupeiqi', 'wupeiqa', 'wupeiqb']

# 范围 [a-z] [0-9] [A-Z]
# import re
# text = "你好twupeiqi,阿斯顿发wupetiqasd 阿士大夫能接受的wutpeiqbff"
# data_list = re.findall(r"t[a-z]", text)
# print(data_list)  # ['tw', 'ti', 'tp']
#
# text = "你好twupeiqi,阿斯顿发wupet2iqasd 阿士大夫能接受的wut1peiqbff"
# data_list = re.findall(r"t[0-9]", text)
# print(data_list)  # ['t2', 't1']
#
# text = "你好twupeiqi,阿斯顿发wupet2iqasd 阿士大夫能接受的wut1peiqbff"
# data_list = re.findall(r"t[0-9][a-z]", text)
# print(data_list)   # ['t2i', 't1p']

# \d 数字
# import re
# text = "你好t11wupeiqi,阿斯顿发wupet22iqasd 阿士大夫能接受的wut8peiqbff"
# data_list = re.findall(r"t\d", text)
# print(data_list)  # ['t1', 't2', 't8']
#
# text = "你好t11wupeiqi,阿斯顿发wupet22iqasd 阿士大夫能接受的wut8peiqbff"
# data_list = re.findall(r"t\d\d", text)
# print(data_list)  # ['t11', 't22']


# \w 字母、数字、下划线（汉字）
# import re
# text = "你t好t11wupeiqi,阿斯顿发wupet21232123iqasd 阿s顿大夫能接受的wut8peiqbff"
# result = re.findall(r"阿\w顿", text)
# print(result)  # ['阿斯顿', '阿s顿']
#
# text = "你t好t11wupeiqi,阿斯顿发wupet21232123iqasd 阿s顿大夫能接受的wut8peiqbff"
# result = re.findall(r"阿\w顿", text, re.ASCII)
# print(result)   # ['阿s顿']


# . 除换行符(\n)以外的任意字符
# import re
# text = "你t好t11wupeiqi,阿斯顿发wupet21232123iqasd 阿s顿大夫能接受的阿\n顿ut8peiqbff"
# result = re.findall(r"阿.顿", text)
# print(result)  # ['阿斯顿', '阿s顿']

# 转义 \  用于匹配一些具有特殊含义的字符 例如 .  *  ?  (  ) {  }  [  ]  ^  $  |  \本身等

# [^x] 匹配除了x以外的任意字符
# \b 匹配一个单词边界，即字与空格间的位置。
# \B 非单词边界匹配。等价于[^\b]
# \s 匹配任何空白字符，包括空格、制表符、换页符等等。等价于 [ \f\n\r\t\v]。注意 Unicode 正则表达式会匹配全角空格符。
# \S 匹配任何非空白字符。等价于 [^ \f\n\r\t\v]。
# \D 非数字 等价于 [^\d]
# \W 等价于[^\w]
# \f 匹配一个换页符
# \r 匹配一个回车符
# \n 匹配一个换行符
# \t 匹配一个制表符
# \v 匹配一个垂直制表符

# ________________________________________________________________________________________
# 2.数量先关
# # {n} 重复n次
# import re
# text = "楼主太牛逼了，在1513125578134343434线想要 s42662578@qq.com 和 xxxxx@live.com谢谢楼主，手机号也可15131253335789，搞起来呀"
# data_list = re.findall(r"\d{12}", text)
# print(data_list)  # ['151312557813', '151312533357']
#
# # {n,} 重复n次或更多次
# data_list = re.findall(r"\d{12,}", text)
# print(data_list)  # ['1513125578134343434', '15131253335789']
#
# # {n,m} 重复n到m次
# data_list = re.findall(r"\d{12,14}", text)
# print(data_list)  # ['15131255781343', '15131253335789']
#
# # *  0次或n次  贪婪
# text = "你好t1wupeiqi,阿斯顿发wupetwdiqasd 阿士大夫能接受的wut18weiqbff"
# data_list = re.findall(r"t\d*w", text)
# print(data_list)  # ['t1w', 'tw', 't18w']
#
# # +  1次或n次  贪婪
# text = "你好t1wupeiqi,阿斯顿发wupetwdiqasd 阿士大夫能接受的wut18weiqbff"
# data_list = re.findall(r"t\d+w", text)
# print(data_list) # ['t1w', 't18w']
#
# # ?  0次或1次  通过在 *、+ 或 ? 限定符之后放置 ?，该表达式从"贪婪"表达式转换为"非贪婪"表达式或者最小匹配。
# text = "你好t1wupeiqi,阿斯顿发wupetwdiqasd 阿士大夫能接受的wut18weiqbff"
# data_list = re.findall(r"t\d?w", text)
# print(data_list)  # ['t1w', 'tw']

# ____________________________________________________________________________
# 3.分组 ()
# 在正则中匹配成功，再去提取局部数据。
import re
# text = "楼主太牛逼了，在线想要 442662578@qq.com和xxxxx@live.com谢谢楼主，手机号也可15131255799，搞起15131255989来呀"
# result = re.findall(r"(151(312\d{5}))", text)
# print(result)  # [('15131255799', '31255799'), ('15131255989', '31255989')]
#
# text = "我的身份证130449197912038879,郭智的身份之是13044919991203887X阿斯顿发士大夫"
# res = re.findall('\d{17}[\dX]', text)
# print(res)  # ['130449197912038879', '13044919991203887X']
#
# text = "我的身份证130449197912038879,郭智的身份之是13044919991203887X阿斯顿发士大夫"
# res = re.findall('\d{6}\d{4}\d{2}\d{2}\d{3}[\dX]', text)
# print(res)  # ['130449197912038879', '13044919991203887X']
#
# text = "我的身份证130449197912038879,郭智的身份之是13044919991203887X阿斯顿发士大夫"
# res = re.findall('(\d{6}(\d{4})(\d{2})(\d{2})\d{3}[\dX])', text)
# print(res)  # [('130449197912038879', '1979', '12', '03'), ('13044919991203887X', '1999', '12', '03')]

# 表示或 |   匹配符号前或后的字符
# text = "楼主15131root太牛15131alex逼了，在线想要 442662578@qq.com和xxxxx@live.com谢谢楼主，手机号也可15131255789，搞起来呀"
# data_list = re.findall(r"(15131(2\d{5}|r\w+太))", text)
# print(data_list)  # [('15131root太', 'root太'), ('15131255789', '255789')]
#
# data_list = re.findall(r"151312\d{5}|r\w+太", text)
# print(data_list)  # ['root太', '15131255789']

# (abc)：将括号内的字符作为一个整体进行匹配，并捕获匹配的内容。
# (?:abc)：将括号内的字符作为一个整体进行匹配，但不捕获匹配的内容（非捕获组）。
import re
text = "2023-10-15"
# pattern = r'((\d{4})-(?:\d{2})-(\d{2}))'
# result = re.match(pattern, text)
# print(result.groups())  # ('2023-10-15', '2023', '15')
# print(result.group())  # 2023-10-15
# print(result.group(1))  # 2023-10-15
# print(result.group(2))   # 2023
# print(result.group(3))   # 15

# (?=abc)：正向先行断言，匹配后面跟着指定模式的字符串，但不包括该模式本身。
# pattern = r'\d{4}-(?=\d{2})'
# result = re.findall(pattern, text)
# print(result) # ['2023-']

# (?!abc)：负向先行断言，匹配后面不跟着指定模式的字符串。但不包括该模式本身
# pattern = r'\d{2}-(?!10)'
# result = re.findall(pattern, text)
# print(result) # ['10-']

# (?<=abc)：正向后行断言，匹配前面跟着指定模式的字符串，但不包括该模式本身。
# pattern = r'(?<=\d{4}-)\d{2}-\d{2}'
# result = re.findall(pattern, text)
# print(result)  # ['10-15']

# (?<!abc)：负向后行断言，匹配前面不跟着指定模式的字符串。但不包括该模式本身
# pattern = r'(?<!23-)\d{2}'
# result = re.findall(pattern, text)
# print(result)  # ['20', '23', '15']

# __________________________________________________________________________________
# 4.起始和结束  ^ 从文本开头开始   $ 到文本结尾结束
# import re
# text = "130449197912038879"
# res = re.findall(r'^\d{17}[\dX]$', text)
# print(res)  # ['130449197912038879']


# ______________________________________________________________________
# 手机号
# import re
# text = "我的手机号是15133377892，你的手机号是1171123啊？"
# data_list = re.findall(r"1[3-9]\d{9}", text)
# print(data_list)  # ['15133377892']

# 邮箱
# import re
# text = "楼主太牛逼了，在线想要 442662578@qq.com和xxxxx@live.com谢谢楼主，手机号也可15131255789，搞起来呀"
# email_list = re.findall(r"\w+@\w+\.\w+", text, re.ASCII)
# print(email_list)  # ['442662578@qq.com', 'xxxxx@live.com']

# text = "楼主太牛逼了，在线想要 442662578@qq.com和xxxxx@live.com谢谢楼主，手机号也可15131255789，搞起来呀"
# email_list = re.findall(r"[a-zA-Z0-9_-]+@[a-zA-Z0-9_-]+\.[a-zA-Z0-9_-]+", text)
# print(email_list)    # ['442662578@qq.com', 'xxxxx@live.com']

