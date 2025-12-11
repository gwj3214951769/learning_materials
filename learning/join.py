# join拼接
name_list = ["北京", "上海", "深圳"]

ret = "=".join(name_list)
print(ret)  # "背景=上海=深圳"

data_list = ["name=wupeiqi", "age=99", "email=xxx.com"]
ret = "&".join(data_list)
print(ret)  # name=wupeiqi&age=99&email=xxx.com
