import configparser

# 1.打开并读取文件（读到内存）
obj = configparser.ConfigParser()
obj.read('my.ini', encoding='utf-8')

# 2.读取节点
v1 = obj.sections()
print(v1)   # ['server', 'client']

# 3.键值对
# v2 = obj.items('server')
# print(v2)     # [('v1', '123'), ('v2', '456')]
# for k, v in v2:
#     print(k, v)

# 4.键值
# v3 = obj.get('server', 'v2')
# print(v3)  # 456

# 5.包含
# v4 = obj.has_section('server')
# print(v4)  # True


# 6.添加（添加到内存）
# obj.add_section('group')
# obj.set('group', 'name', 'zhangshan')
# obj.set('group', 'age', '19')
# with open('my.ini', mode='w', encoding='utf-8') as f:
#     obj.write(f)

# 7.删除
# obj.remove_section('group')
# with open('my.ini', 'w', encoding='utf-8') as f:
#     obj.write(f)

# 8.删除
# obj.remove_option('server', 'v2')
# with open('my.ini', 'w', encoding='utf-8') as f:
#     obj.write(f)

# 9.修改
# obj.set('server', 'v1', '999')
# with open('my.ini', 'w', encoding='utf-8') as f:
#     obj.write(f)
