# 1.将Python内置的模块（功能导入）
import smtplib
from email.mime.text import MIMEText
from email.utils import formataddr

# 2.构建邮件内容
msg = MIMEText('hhhhh','html','utf-8')
msg['Subject'] = "ooooooo"  # 主题
msg['From'] = formataddr(["ggg","xxxx@163.com"])  # 自己名字/自己邮箱
msg['to'] = "xxx@qq.com"    # 目标邮箱

# 3.发送邮件
server = smtplib.SMTP_SSL('smtp.163.com')
server.login('xxxx@163.com','xxx')  # 账户/授权码
server.sendmail('xxxx@163.com','xxx@qq.com', msg.as_string()) # 自己邮箱/目标邮箱/内容
server.quit()
