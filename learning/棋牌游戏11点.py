import random

poker_list = []
user_list = ["alex", "ajmj", "wilnn"]
color_list = ['梅花', '黑桃', '红桃', '方块']
l1 = [('大王', '0.5'), ('小王', 0.5)]
poker_list.extend(l1)
for color in color_list:
    print(color)
    for i in range(2, 11):
        poker = (f'{color}{i}', i)
        poker_list.append(poker)
    for j in ['J', 'Q', 'K', 'A']:
        poker = (f'{color}{j}', 0.5)
        poker_list.append(poker)
# print(len(poker_list), poker_list)

result = {}
for user in user_list:
    score = 0
    index = random.randint(0, len(poker_list) - 1)
    poker = poker_list.pop(index)
    score += poker[1]
    print(f"给[{user}],发了一张牌{poker[0]},牌面得分是{poker[1]}，总得分是{score}")
    while True:
        choice = input(f'尊敬的用户[{user}]，输入Y/y要牌N/n不要牌:').strip()
        if not choice:
            continue
        if choice.upper() == 'Y':
            index = random.randint(0, len(poker_list) - 1)
            poker = poker_list.pop(index)
            score += poker[1]
            print(f"给[{user}],发了一张牌{poker[0]},牌面得分是{poker[1]}，总得分是{score}")
            if score > 11:
                print('你的总牌值得分超过了11点，爆掉了，不带你玩了')
                score = 0
                break

        elif choice.upper() == 'N':
            print('您不要牌了，您的游戏结束了，最后得分正在计算中....')
            break
        else:
            print('输入有误')
    print('您不要牌了，您的游戏结束了，最后得分正在计算中....')
    result[user] = score
print('游戏结束，得分情况如下: \n', result)
print(111, result.values(), sum(result.values()))
if sum(result.values()) == 0:
    print('三个小趴菜，都是0分')
else:
    win = sorted(result, key=lambda k: result[k])[-1]
    print(f'最后的胜利者是：{win}, 得分：{result[win]}')