# 腾讯接口API
from xml.etree import ElementTree

text = """
<xml>
  <ToUserName>武沛齐</ToUserName>
  <FromUserName>root</FromUserName>
  <CreateTime>1348831860</CreateTime>
  <MsgType>text</MsgType>
  <Content>吃饭了</Content>
  <MsgId>1234567890123456</MsgId>
  <MsgDataId>xxxx</MsgDataId>
  <Idx>11</Idx>
</xml>
"""
data_dict = {}
root = ElementTree.XML(text)
for node in root:
    # print(node)
    print(node.tag, node.text)
    data_dict[node.tag] = node.text
print(data_dict)