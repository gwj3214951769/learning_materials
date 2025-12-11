import requests
import moviepy


# 视频.mp4 url
# url="https://xy153x35x231x82xy2408y873cy6011y3yy82xy.mcdn.bilivideo.cn:4483/upgcxcode/18/83/30805198318/30805198318-1-100047.m4s?e=ig8euxZM2rNcNbdlhoNvNC8BqJIzNbfqXBvEqxTEto8BTrNvN0GvT90W5JZMkX_YN0MvXg8gNEV4NC8xNEV4N03eN0B5tZlqNxTEto8BTrNvNeZVuJ10Kj_g2UB02J0mN0B5tZlqNCNEto8BTrNvNC7MTX502C8f2jmMQJ6mqF2fka1mqx6gqj0eN0B599M=\u0026oi=0x240e0370601b7990e1f761dadee6c2c6\u0026mid=0\u0026gen=playurlv3\u0026os=mcdn\u0026nbs=1\u0026uipk=5\u0026platform=pc\u0026trid=0000b778fec8e2704ae9b350b829a62d26du\u0026deadline=1751638785\u0026og=hw\u0026upsig=2c0dbdf50676fef0406949d0e01d12b7\u0026uparams=e,oi,mid,gen,os,nbs,uipk,platform,trid,deadline,og\u0026mcdnid=50030257\u0026bvc=vod\u0026nettype=0\u0026bw=183052\u0026buvid=DA00F0D2-4F66-0047-6888-44E59B1E4A5391221infoc\u0026build=0\u0026dl=0\u0026f=u_0_0\u0026agrr=0\u0026orderid=0,3"
# 音频.mp3 url
url = "https://xy115x56x242x47xy.mcdn.bilivideo.cn:4483/upgcxcode/18/83/30805198318/30805198318-1-30216.m4s?e=ig8euxZM2rNcNbdlhoNvNC8BqJIzNbfqXBvEqxTEto8BTrNvN0GvT90W5JZMkX_YN0MvXg8gNEV4NC8xNEV4N03eN0B5tZlqNxTEto8BTrNvNeZVuJ10Kj_g2UB02J0mN0B5tZlqNCNEto8BTrNvNC7MTX502C8f2jmMQJ6mqF2fka1mqx6gqj0eN0B599M=\u0026os=mcdn\u0026deadline=1751640839\u0026nbs=1\u0026uipk=5\u0026platform=pc\u0026gen=playurlv3\u0026og=hw\u0026trid=00002e498bd5f76f46d1827f87e7db67badu\u0026mid=0\u0026oi=0x240e0370601b7990e1f761dadee6c2c6\u0026upsig=3409fa5180d97b83e98ffba8fce5586f\u0026uparams=e,os,deadline,nbs,uipk,platform,gen,og,trid,mid,oi\u0026mcdnid=50033044\u0026bvc=vod\u0026nettype=0\u0026bw=37058\u0026agrr=0\u0026buvid=DA00F0D2-4F66-0047-6888-44E59B1E4A5391221infoc\u0026build=0\u0026dl=0\u0026f=u_0_0\u0026orderid=0,3"
headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/112.0.0.0 Safari/537.36",
    'Referer': 'https://www.bilibili.com/video/BV1cK34zWEX6/?spm_id_from=333.337.search-card.all.click',

}
res = requests.get(url=url, headers=headers)
print(res.status_code)  # 200
print(res.encoding)  # None 视频是二进制所以没有
print(res.headers)  # 请求响应头
# print(res.content)  # 视频元数据
# 视频总大小（字节）
file_size = int(res.headers['Content-Length'])

downloaded_size = 0
file_object = open('./files/最难就业季.mp3', mode='wb')
# 分块读取下载的视频文件（最多一次读128字节），并逐一写入到文件中。len(chunk)表示实际读取到每块的视频文件大小。
for chunk in res.iter_content(128):
    downloaded_size += len(chunk)
    file_object.write(chunk)
    file_object.flush()  # 将内存数据刷到磁盘上
    message = "视频总大小为：{}字节，已下载{}字节".format(file_size, downloaded_size)
    print(message)

file_object.close()
res.close()  # 关闭请求