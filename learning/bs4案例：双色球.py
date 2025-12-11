import re

import requests
from bs4 import BeautifulSoup

res = requests.get(
    url='https://m.78500.cn/kaijiang/ssq/',
    headers={
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/112.0.0.0 Safari/537.36",
    }
)
cookies_dict = res.cookies.get_dict()
print(cookies_dict)  # {'__jsluid_s': '802d6527efb60ed4b32cef1e9dc447bc'}
# print(res.text)
soup = BeautifulSoup(res.text, features='html.parser')
parent_area = soup.find(name='article', attrs={'class': 'list'})
# print(parent_area)
section_list = parent_area.find_all(name='section', attrs={'class': 'item'})
for section in section_list:
    # print(section)
    title = section.find(name='strong').text
    date = section.find(name='span').text
    date_new = re.findall(r'\d{4}-\d{2}-\d{2}', date)[0]
    code = section.find(name='p').text
    print(title, code, date_new)


res = requests.post(
    url='https://m.78500.cn/kaijiang/ssq/',
    headers={
        "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/112.0.0.0 Safari/537.36",
        # 'referer': 'https://m.78500.cn/kaijiang/ssq/',
        # 'cookie': '__jsluid_s=5d0e98ac3b78dde73d6f6ac130c984c2; Hm_lvt_04f41dcf6d388d39feb87abb77da8596=1742054102; HMACCOUNT=C4B47FDB2688790F; HqFg_CBBSESSID=03cf336e26c4a73aabba0646d454a8bf; Hm_lpvt_04f41dcf6d388d39feb87abb77da8596=1742055601',
        # 'content-type': 'application/x-www-form-urlencoded',
        # 'accept':'application/json',
        'x-requested-with': 'XMLHttpRequest',

    },
    cookies=cookies_dict

)
cookies_dict = res.cookies.get_dict()
print(cookies_dict) # {'HqFg_CBBSESSID': '412052375ea6bf5bd34b3d4249b5b565'}
# print(res.text)
data_dict = res.json()
# print(data_dict)
for row in data_dict['list']:
    # print(row)
    title = row['qishu']+'期'
    code = ''.join(row['result'])
    date = row['date']
    print(title, code, date)
print('-----------------------------------------')




