import time

# 1.获取时间戳（自1970年1月1日至现在经过的秒数）
# v1 = time.time()
# print(v1, type(v1))  # 1741702704.8184812 <class 'float'>

# 2.主动停止
# while True:
#     time.sleep(1)
#     print(123)


# 字符串格式，写入文件+网络传输
# v1 = "2023年10月19号 15:33"
# v2 = "2023-10-19"
# print(v1, v2)  # 2023年10月19号 15:33 2023-10-19

# datetime格式，时间的加减
# import datetime
# v1 = datetime.datetime.now()  # 对象
# print(v1, type(v1))  # 2025-03-11 22:26:34.115590 <class 'datetime.datetime'>

# ____________________________________________
# 字符串 -> datetime类型    strptime
# text = "2023-05-02"
# from datetime import datetime
# res = datetime.strptime(text,"%Y-%m-%d")
# print(res, type(res))   # 2023-05-02 00:00:00 <class 'datetime.datetime'>


# datetime类型 -> 字符串    strftime
# from datetime import datetime
# res = datetime.now()
# print(res, type(res))   # 2025-03-11 22:46:03.828546 <class 'datetime.datetime'>
# date_string = res.strftime("%Y-%m-%d")
# print(date_string, type(date_string))  # 2025-03-11 <class 'str'>

# 时间戳 -> datetime类型    fromtimestamp
# from datetime import datetime
# import time
# v1 = time.time()
# res = datetime.fromtimestamp(v1)
# print(res,type(res))    # 2025-03-11 22:49:20.749743 <class 'datetime.datetime'>

# datetime类型->时间戳
# from datetime import datetime
# res = datetime.now()
# result = res.timestamp()
# print(result, type(result))  # 1741704780.006679 <class 'float'>

# from datetime import datetime,timedelta
# ctime = datetime.now()
# print(ctime)  # 2025-03-12 18:24:46.059188
# value = ctime + timedelta(days=8,hours=36,minutes=10,seconds=10,weeks=1,microseconds=123,milliseconds=211)
# print(value, type(value))  # 2025-03-29 06:34:56.270311 <class 'datetime.datetime'>
# ------------------------------------------------------------------------------
# from datetime import datetime
# user = input("用户名：")
# pwd = input("密码：")
# date_string = datetime.now().strftime("%Y-%m-%d")
# # print(date_string, type(date_string))
# with open(date_string + ".txt", mode='a', encoding='utf-8') as f:
#     f.write(f"{user},{pwd},{date_string}\n")


# 考勤处理
# from datetime import datetime
# v1 = "2023-05-04 09:01:11"
# start_date = datetime.strptime(v1, "%Y-%m-%d %H:%M:%S")
# print(start_date)
# v2 = "2023-05-04 19:11:01"
# end_date = datetime.strptime(v2, "%Y-%m-%d %H:%M:%S")
# print(end_date)
# interval = end_date - start_date
# print(interval.seconds,type(interval))  # 36590 <class 'datetime.timedelta'>
# print(60 * 60 * 8)   # 28800


# from datetime import datetime
# user_dict = {}
# with open("dingding.txt", mode="r", encoding="utf8") as f:
#     for line in f:
#         line = line.strip()
#         if not line:
#             continue
#         name, data_string = line.split(",")
#         if name in user_dict:
#             user_dict[name].append(data_string)
#         else:
#             user_dict[name] = [data_string]
# # print(user_dict)
# for name, history in user_dict.items():
#     # print(name, history)
#     if len(history) < 2:
#         print(name, "缺少打卡记录")
#         continue
#     start_str = history[0]
#     start_date = datetime.strptime(start_str,"%Y-%m-%d %H:%M:%S")
#     end_str = history[-1]
#     end_date = datetime.strptime(end_str,"%Y-%m-%d %H:%M:%S")
#     interval = end_date - start_date
#     # print(start_date, end_date, interval)
#     if interval.seconds >= (8 * 60 * 60):
#         print(name, "正常考勤")
#     else:
#         print(name, "异常考勤")








