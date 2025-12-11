import requests
from bs4 import BeautifulSoup
import re

# 1.发送网络请求，获取文本数据
res = requests.get(
    url="https://s.10010.com/bj/mobile/",
)
# print(res.text)

# 2.解析数据bs4
soup = BeautifulSoup(res.text, features="html.parser")
# print(soup)

# 3.寻找特征+获取内部元素
tag = soup.find(name="div", attrs={"id": "goodsList"})
# print(tag)
li_list = tag.find_all(name="li", attrs={"class": "goodsLi"})
for li in li_list:
    # print(li)
    img = li.find(name="img")
    title = img.attrs["title"]
    img_src = img.attrs["src"]
    price = li.find(name="label", attrs={"class": "priceD"}).text
    comment = li.find(name="p", attrs={"class": "evalNum"}).text
    title_new = re.findall(r'】([\w ()（）“”，]+)', title)[0]
    price_num = re.findall(r'￥(\d+)', price)[0]
    comment_num = re.findall(r'已有(\d+)人评价', comment)[0]
    print(title_new, img_src, price_num, comment_num, sep='\n')
    # 根据URL去发送请求，下载图片的内容
    # response = requests.get(url=img_src)
    # # print(response.content) # 二进制原始数据
    # with open(rf'img\{title_new}.png', mode='wb') as f:
    #     f.write(response.content)

    #print('-------------------------------------------------------------------')

