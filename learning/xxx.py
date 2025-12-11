import pack
# 运行该程序时也会运行pack中的__init__.py
print(700//200)

# 断言
# 验证变量值
x = 10
assert x == 10, "x 应该等于 10"

# 验证列表不为空
my_list = [1, 2, 3]
assert len(my_list) > 0, "列表不能为空"

# 验证函数返回值
def add(a, b):
    return a + b

result = add(2, 3)
assert result == 5, f"2+3 应该等于 5，但得到 {result}"
