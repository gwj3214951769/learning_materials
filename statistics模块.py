"""statistics 是 Python 标准库中用于数值型数据基础统计计算的模块。
它的设计定位是“图形计算器和科学计算器”的水平，并非 NumPy、SciPy 或专业统计软件包的替代品。
如果你的需求是基础统计量、小规模数据或需要避免引入第三方依赖，这个模块非常合适。"""
# print(__doc__)

"""
# 中心位置（平均值与典型值）
mean(data)	算术平均数
fmean(data, weights=None)	快速的浮点算术平均数，支持可选权重
geometric_mean(data)	几何平均数
harmonic_mean(data)	调和平均数
median(data)	中位数（中间值）
median_low(data) / median_high(data)	低中位数 / 高中位数（数据点数为偶数时返回两个中间值中较小的/较大的）
median_grouped(data, interval=1.0)	分组数据的中位数估计
mode(data)	单个众数（出现最多的值）
multimode(data)	众数列表（可能不止一个）
quantiles(data, n=4)	将数据按等概率分为 n 个区间，返回分隔点列表

# 分散程度
pstdev(data)	总体标准差
pvariance(data)	总体方差
stdev(data)	样本标准差（使用 N-1 自由度）
variance(data)	样本方差
# 关键区分：pvariance/pstdev 用于你拥有完整总体数据的场景；variance/stdev 用于你只有总体的一个样本的场景。
两者分母不同（N vs N-1），后者是对总体方差的无偏估计。

#  两个变量之间的关系
covariance(x, y)	样本协方差
correlation(x, y, *, method='linear')	皮尔逊（'linear'）或斯皮尔曼（'ranked'）相关系数
linear_regression(x, y, *, proportional=False)	简单线性回归的斜率与截距

# 概率密度与正态分布
kde(data) / kde_random(data)：基于数据估算概率密度分布，并从中随机采样（Python 3.13 新增）
NormalDist(mu=0.0, sigma=1.0)：创建正态分布对象，支持 
pdf()、cdf()、inv_cdf()、quantiles()、overlap()、from_samples()、samples() 等方法

from_samples(data) 可以从样本数据反推正态分布参数；samples(n, seed=None) 可以生成可复现的随机样本。
correlation() 在 Python 3.12 中新增了斯皮尔曼等级相关系数支持（method='ranked'），
同时切换到了更快的算法。linear_regression() 的 proportional 参数在 3.11 加入，3.13 也切换到了更快的算法。

# 版本变化（3.12 → 3.13）
3.12：correlation() 支持斯皮尔曼相关系数。
3.13：新增 kde() 与 kde_random()；NormalDist 的采样算法优化（旧结果可通过
 random.seed() + random.gauss() 复现）；quantiles() 在输入仅含单个数据点时不再抛出异常，
 允许估计随样本增加逐步精细化。
 
 数据类型支持：默认支持 int、float、Decimal、Fraction。混合类型的行为是未定义的，需要先用 map(float, data) 统一类型。

NaN 问题：median()、mode()、multimode()、quantiles() 等涉及排序或计数的函数，
遇到 NaN 时会产生未定义或反直觉的结果。调用前应当先过滤掉 NaN：
from math import isnan
from itertools import filterfalse
clean = list(filterfalse(isnan, data))
空数据：mean()、pvariance() 等函数在输入为空时会抛出 StatisticsError（ValueError 的子类）。

性能取舍：statistics 模块追求的是精度和标准库零依赖，
而非大规模数据下的速度。如果数据量在数万以上，NumPy/SciPy 通常是更合适的选择。


"""
from statistics import NormalDist

nd = NormalDist(mu=100, sigma=15)   # 均值 100，标准差 15
print(nd.cdf(115))                  # P(X <= 115)  0.8413447460685428
print(nd.inv_cdf(0.975))            # 95% 分位点  129.3994597681008
print(nd.quantiles(n=4))            # 四分位分隔点[reference:13] [89.88265374705878, 100.0, 110.11734625294122]

import statistics

sample_data = [-2.1, -1.3, -0.4, 1.9, 5.1, 6.2]

# 使用 kde() 构建概率密度函数
pdf_func = statistics.kde(sample_data, h=1.5)

# pdf_func 是一个函数，可以计算特定点的概率密度
density_at_zero = pdf_func(0.0)
print(f"在 x=0 处的概率密度估计值: {density_at_zero}")


import statistics

sample_data = [-2.1, -1.3, -0.4, 1.9, 5.1, 6.2]

# 创建一个随机抽样函数，使用与上面相同的带宽
# 用样本 sample_data、带宽 1.5 和固定随机种子 8675309，
# 创建一个可复现的 KDE 随机采样器；调用 rand() 时才真正生成随机样本。
rand_func = statistics.kde_random(sample_data, h=1.5, seed=8675309)

# 调用 rand_func() 10次，生成10个新的随机样本
new_samples = [rand_func() for _ in range(10)]
print("新生成的随机样本:", [round(x, 1) for x in new_samples])
# 输出示例: [0.7, 6.2, 1.2, 6.9, 7.0, 1.8, 2.5, -0.5, -1.8, 5.6]