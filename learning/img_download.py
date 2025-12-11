import pymysql
import requests

# 1.连接MySQL
conn = pymysql.connect(host="127.0.0.1", port=3306, user='root', passwd="root", charset='utf8', db='novel')
cursor = conn.cursor(cursor=pymysql.cursors.DictCursor)

# 2.发送指令
cursor.execute("select img_src, id  from book")

# 获取符合条件的所有数据
data_list = cursor.fetchall()
for data in data_list:
    print(data)

    response = requests.get(url=data['img_src'])
    # # print(response.content)
    # with open(rf"..\media\book\{data['id']}.jpg", mode='wb') as f:
    #     f.write(response.content)





# 3.关闭
cursor.close()
conn.close()