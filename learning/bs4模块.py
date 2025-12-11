import requests
from bs4 import BeautifulSoup

res = requests.get(
    url='https://www.autohome.com.cn/news/'
)

# 以相应的编码读取文本 <meta charset="gb2312" />
res.encoding = 'gb2312'
# print(res.text)  # 获取文本字符串

# # 1.将文本交给BeautifulSoup进行处理   features='html.parsery  指定解析器类型进行解析
soup = BeautifulSoup(markup=res.text, features='html.parser')

# # 2.使用对象就是整个文本根据特征寻找标签
# tag = soup.find(name='div', attrs={'id': 'auto-channel-lazyload-article'})
# # print(tag)
#
# # 3.继续往下找
# li_list = tag.find_all('li')
# # print(li_list)
# for li in li_list:
#     # print(li)
#     h3_tag = li.find('h3')
#     if not h3_tag:
#         continue
#     p_tag = li.find('p')
#     img_tag = li.find('img')
#     print(h3_tag.text)
#     print(p_tag.text)
#     print(img_tag.attrs['src'])
#     print('--------------------------------------')


tag = soup.find('ul', attrs={'id': 'tagInfo'})
# print(tag)
li_list = tag.find_all(name='li')
for li in li_list:
    name_tag = li.find(name='div', attrs={'class': 'editorname'})
    # print(name_tag.text)  # 标签中的所有文本
    src = li.find(name='img').attrs['src']
    src_url = "https:" + src
    print(name_tag.text, src_url)

    # 根据URL去发送请求，下载图片的内容
    response = requests.get(url=src_url)
    # print(response.content) # 二进制原始数据
    with open(rf'img\{name_tag.text}.jpg', mode='wb') as f:
        f.write(response.content)
