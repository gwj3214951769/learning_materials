text = """
<data>
    <country name="Liechtenstein" id="123123">
        <rank updated="no">2</rank>
        <year>2023</year>
        <gdppc>141100</gdppc>
        <neighbor direction="E" name="Austria" />
        <neighbor direction="W" name="Switzerland" />
    </country>
     <country name="Panama">
        <rank updated="yes">69</rank>
        <year>2026</year>
        <gdppc>13600</gdppc>
        <neighbor direction="W" name="Costa Rica" />
        <neighbor direction="E" name="Colombia" />
    </country>
</data>
"""
from xml.etree import ElementTree

root = ElementTree.XML(text)

# for node in root:
    # <Element 'country' at 0x000002399A3C28E0>
    # <Element 'country' at 0x000002399A3C2AC0>
    # print(node)
#     for child in node:
#         print(child.tag, child.text, child.attrib)

# 1.第一个
# node = root.find("country")
# print(node)  # <Element 'country' at 0x000001DBC17CE890>
# print(node.tag)  # country   （标签）
# print(node.attrib)  # {'name': 'Liechtenstein', 'id': '123123'}   （属性）

# 2.找到多个
# node_list = root.findall("country")
# print(node_list)  # [<Element 'country' at 0x00000117AEE4E890>, <Element 'country' at 0x00000117AEE4EA70>]
# for node in node_list:
#     print(node.tag, node.attrib)

# 3.继续向下找
# node_list = root.findall("country")
# for node in node_list:
    # print(node)
    # print(node.tag, node.attrib)
    # res = node.getchildren()
    # print(res)
    # rank = node.find("rank")
    # <Element 'rank' at 0x00000293ABD9E890>
    # <Element 'rank' at 0x00000293ABD9EA70>
    # print(rank)
    # 2 {'updated': 'no'}
    # 69 {'updated': 'yes'}
    # print(rank.text, rank.attrib)
    # for child in node:
        # print(child)
        # print(child.tag, child.text, child.attrib)

