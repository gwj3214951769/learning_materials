# count = 0
# for i in range(1,101):
#     if i % 2 == 0:
#         count = count + i
# print(count)

# 列举Python中布尔值为False的对象
"""
False
None
空字符串/空元组/空列表/空字典/空集合
0

python中，一切皆对象，且，对象自带布尔值
"""
# 可以通过一个内置的bool函数来确认
# bool函数返回传入对象的bool结果
# print(bool(1))   # True
# print(bool(0))  # False
# print(bool(True))  # True
# print(bool(False))  # False
# print(bool(None))  # False
# print(bool(''))   # False
# print(bool({}))  # False
# print(bool([]))  # False
# print(bool(()))   # False
# print(bool(set()))  # False
# def foo():
#     pass
# print(bool(foo()))  # False
# print(bool(foo))  # True


# ___________________________________________
# while True:
#     score = input("请输入一个分值：").strip()
#     if not score:
#         continue
#     if score.upper() == "Q":
#         break
#     if not score.isdecimal():
#         print('输入的值不是数字')
#         continue
#     score = int(score)
#     if score > 100:
#         print("分值超过规定范围，取值范围0-100")
#         continue
#     elif 90<= score <= 100:
#         print('A')
#     elif 80<= score < 90:
#         print('B')
#     elif 70<= score < 80:
#         print('C')
#     elif 60<= score < 70:
#         print('D')
#     else:
#         print('E')


# 有序 list str tuple
# 无序 set dict


# while True:
#     content = input("请输入内容：")
#     content_list = content.split("+")
#     print(content_list)   # ['1 ', ' 7 ', ' 9', '1']  int后空格会自动去掉
#     total = 0
#     for i in content_list:
#         total += int(i.strip())
#     print(total)
# print(int('  7 ') + int(' 1\n\t') + int('\t\n 2\n\t'))  # 10  int自动strip
# print(str( ('7') ) + str(10))  # 710



while True:
    print('A: 走大路回家\nB: 走小路回家\nC: 绕道回家')
    choice = input('请选择A/B/C?: ').strip()
    if choice.upper() == 'A':
         cmd = input('公交车还是步行？: ')
         if cmd == '公交车':
             print('十分钟到家')
             break
         elif cmd == '步行':
             print('二十分钟后到家')
             break
    elif choice.upper() == 'B':
        print('走小路回家')
        break
    elif choice.upper() == 'C':
        cmd = input('网吧玩会儿？还是在游戏厅玩儿会儿？\n网吧\n游戏厅\n请输入你的选择: ').strip()
        if cmd == "游戏厅":
            print("一个半小时到家，爸爸在家，拿棍等你。")
        elif cmd == "网吧":
            print('两个小时到家，妈妈已做好了战斗准备。')
    else:
        print('输入有误')



