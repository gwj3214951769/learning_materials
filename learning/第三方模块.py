# pip install requests  下载
# pip uninstall requests  卸载

# 使用pip从镜像源下载Python包
# pip install matplotlib -i https://pypi.tuna.tsinghua.edu.cn/simple

# 配置pip源
# pip config set global.index-url https://pypi.douban.com/simple/
#  腾讯云PyPI镜像源 https://mirrors.cloud.tencent.c-om/pypi/simple

# pip将会恢复到使用默认的PyPI源（https://pypi.org/simple/）
# pip config unset global.index-url

# 查看下载的第三方模块
# pip list

# 将第三方模块相关信息保存到requirements.txt文件中
# pip freeze > requirements.txt

# 下载文件中所有的第三方模块
# pip install -r requirements.txt

# 知乎评论
# import requests
# import json
#
# res = requests.get(
#     url='https://www.zhihu.com/api/v4/comment_v5/answers/22637739638/root_comment?order_by=score&limit=20&offset=',
#     headers={
#         "cookie": "_xsrf=DN2MztRsD2ZWI1QNZ1ZSCvymG781c1wY; Hm_lvt_d7c7037093938390bc160fc28becc542=1716860412; _zap=68ca7e88-0e73-4820-851c-d99645d86b5f; q_c1=5e931434a8cf4bfd92ebf66f9720b4d6|1730810590000|1730810590000; d_c0=AFDSixLbCBqPTrLgOZldptZ8FCPj02xPkXY=|1740050898; __zse_ck=004_SYzTJbCRyi7IFFG3t26Uc4l77SdsOxFXnr=du7AbitJExwsvs46JXJepsSJ2nN8N9mPwnxd1lwJd58ug8VTDt7HEh929PSzFNFCvjssgjisheVsRicY4HWK8p5HyM26f-pCGEU0ZX+CYy9nJ5EERghd0bXR2ENM1ZbCeHSTIP7QbzuujoxAsA49cdgejXLU2zV5+LfDtOFESsFS3LVb2uX6KR1MY7AzueymB54jl+jLCV2cbGb/w8L9Odut62xvI+; Hm_lvt_98beee57fd2ef70ccdd5ca52b9740c49=1740050902,1740995063,1741875731,1742033528; HMACCOUNT=C4B47FDB2688790F; z_c0=2|1:0|10:1742033528|4:z_c0|80:MS4xejBoeVJ3QUFBQUFtQUFBQVlBSlZUZmZIc21nYWtCc2xnZEhvT2tjLVEycjQyZDhIbVFIbTZBPT0=|75a9909abe1d1f39bc467c62f1570ab94888b64e207fca64f0730b7e621f5316; SESSIONID=wmd6a0Pjshe5Kvf9KfANdbGyp2i85p9Hm1FbOBxIbGm; JOID=VlkSAUm4AWDleKINFL4ie_b4euQBymoB0x-XW3vNbAPVM9JuK8FQsIR7oQ4RMkSRTTpPpkJylC6LL8hYXN1dJuU=; osd=Ul4XBU68BmXhf6YKEbolf_H9fuMFzW8F1BuQXn_KaATQN9VqLMRUt4B8pAoWNkOUST1LoUd2kyqMKsxfWNpYIuI=; Hm_lpvt_98beee57fd2ef70ccdd5ca52b9740c49=1742034636; BEC=ec64a27f4feb1b29e8161db426d61998; tst=r; unlock_ticket=ALBYKove6hYmAAAAYAJVTdVd1WcEmtq1biKRk-iJxXSW9kpfpyl-pA==",
#         "referer": "https://www.zhihu.com/",
#         'user-agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36',
#         'x-zse-93': '101_3_3.0',
#         'x-zse-96': '2.0_NmzG0gNfn9vAyZmvtjqJWRjLD0WBKe2qRlJgkBRYTqGopQXTOmXlow/uSPr4Nac3',
#     }
# )
# # print(res.text)
# data_dict = json.loads(res.text)
# # print(data_dict)
# for row in data_dict['data']:
#     content = row['content']
#     name = row['author']['name']
#     headline = row['author']['headline']
#     print(name, content, headline, sep='\n')
#     print("---------------------------------------------")

# ______________________________________________________________________________________
# import json
# import requests
# res = requests.get(
#     url="https://www.zhihu.com/api/v4/comment_v5/articles/545093058/root_comment?order_by=score&limit=20&offset="
# )
# data_dict = json.loads(res.text)
# for row in data_dict['data']:
#     content = row['content']
#     name = row['author']['name']
#     print(name, content)

# _________________________________________________________________________

# 豆瓣电影
import requests
import json

res = requests.get(
    url="https://movie.douban.com/j/search_subjects?type=movie&tag=%E8%B1%86%E7%93%A3%E9%AB%98%E5%88%86&sort=recommend&page_limit=20&page_start=20",
    headers={
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/112.0.0.0 Safari/537.36"
    }
)
# data_dict = json.loads(res.text)
data_dict = res.json()
# print(data_dict)
for row in data_dict['subjects']:
    print(row['title'], row['url'])