from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
import numpy as np
import pandas as pd
from xgboost.sklearn import XGBRegressor

import matplotlib.pyplot as plt
from matplotlib import rcParams
import seaborn as sns

# 设置输出全部结果 而非只有最后一个
from IPython.core.interactiveshell import InteractiveShell

InteractiveShell.ast_node_interactivity = "all"

data = pd.read_csv("books3.csv")
# 查看数据集结构
# data.shape
col_cate = ['channel', 'category', 'state']  # 分类特征
col_num = ['word_count', 'rating', 'reading_count', 'popularity_value']  # 连续（数值）特征

from sklearn.preprocessing import LabelEncoder  # 用于数据预处理模块的标签编码

# LabelEncode编码方式
# 对分类变量编码
for k in col_cate:
    le = LabelEncoder()
    data[k] = le.fit_transform(data[k])

data = data[['channel', 'category', 'state', 'word_count', 'reading_count', 'popularity_value', 'rating']]

# 查看目前数据集中变量之间的相关系数
corr = data.corr()
print(corr)

# 设置正常显示图、负号和中文
# %matplotlib inline
plt.rcParams['font.family'] = 'SimHei'
plt.rcParams['axes.unicode_minus'] = False  # 用来正常显示负号


X = data.iloc[:, 0:6].values

y = data.iloc[:, [6]].values

# print(X)

# 划分训练集和测试集
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.05, random_state=2021)

# 训练模型
regressor = DecisionTreeRegressor(
    criterion="squared_error",  # 分裂标准：均方误差（MSE）默认
    max_depth=None,
    min_samples_split=2,
    min_samples_leaf=10,
    max_features=None,
    random_state=2021
)

regressor.fit(X_train, y_train)

# 预测并评估
y_pred = regressor.predict(X_test)
# print(y_pred)

mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print(f"MSE: {mse:.4f}")
print(f"RMSE: {rmse:.4f}")
print(f"MAE: {mae:.4f}")
print(f"R² Score: {r2:.4f}")

# 训练集预测并评估
t_y_pred = regressor.predict(X_train)
# print(t_y_pred)

mse = mean_squared_error(y_train, t_y_pred)
rmse = np.sqrt(mse)
mae = mean_absolute_error(y_train, t_y_pred)
r2 = r2_score(y_train, t_y_pred)

print(f"MSE: {mse:.4f}")
print(f"RMSE: {rmse:.4f}")
print(f"MAE: {mae:.4f}")
print(f"R² Score: {r2:.4f}")

print('______________________________________________')
# 训练随机森林模型
rf = RandomForestRegressor(
    n_estimators=100,
    max_depth=20,
    #max_features='sqrt',
    random_state=2021
)
rf.fit(X_train, y_train)

# 预测并评估
y_pred = rf.predict(X_test)
print(f"MSE: {mean_squared_error(y_test, y_pred):.4f}")
print(f"R² Score: {r2_score(y_test, y_pred):.4f}")

# print('_________________________________________________________________')

from sklearn.ensemble import GradientBoostingRegressor

# 梯度提升回归模型
gb_regressor = GradientBoostingRegressor(random_state=2021)

# 使用交叉验证评估梯度提升回归
gb_cv_scores = cross_val_score(gb_regressor, X, y, cv=5, scoring='neg_mean_squared_error')

print("Gradient Boosting Cross-validation MSE scores: ", -gb_cv_scores)
print("Gradient Boosting Average MSE from cross-validation: ", -gb_cv_scores.mean())

# 训练梯度提升回归模型并评估
gb_regressor.fit(X_train, y_train)
gb_y_pred = gb_regressor.predict(X_test)

# 计算评估指标
gb_mse = mean_squared_error(y_test, gb_y_pred)
gb_rmse = np.sqrt(gb_mse)
gb_mae = mean_absolute_error(y_test, gb_y_pred)
gb_r2 = r2_score(y_test, gb_y_pred)

print(f"Gradient Boosting MSE: {gb_mse:.4f}")
print(f"Gradient Boosting RMSE: {gb_rmse:.4f}")
print(f"Gradient Boosting MAE: {gb_mae:.4f}")
print(f"Gradient Boosting R² Score: {gb_r2:.4f}")

# # 支持向量回归（SVR）
#
# from sklearn.svm import SVR
# from sklearn.pipeline import make_pipeline
# from sklearn.preprocessing import StandardScaler
#
# svr = make_pipeline(
#     StandardScaler(),
#     SVR(
#         kernel='rbf',
#         C=1.5,
#         epsilon=0.1,
#         gamma='scale'
#     )
# )
# # 适合小数据集，需要特征缩放
# svr.fit(X_train, y_train)
# # 预测并评估
# y_pred = svr.predict(X_test)
# print(f"MSE: {mean_squared_error(y_test, y_pred):.4f}")
# print(f"R² Score: {r2_score(y_test, y_pred):.4f}")
#
# print('_______________________________________________________')
# # K近邻回归
# from sklearn.neighbors import KNeighborsRegressor
#
# knn = KNeighborsRegressor(
#     n_neighbors=15,
#     weights='distance',
#     metric='manhattan'
# )
#
# # 适合局部模式明显的数据
# knn.fit(X_train, y_train)
# y_pred = knn.predict(X_test)
# print(f"MSE: {mean_squared_error(y_test, y_pred):.4f}")
# print(f"R² Score: {r2_score(y_test, y_pred):.4f}")
#
# print('__________________________________________________________')
# # 神经网络
# # 简单MLP
# from sklearn.neural_network import MLPRegressor
#
# mlp = MLPRegressor(
#     hidden_layer_sizes=(64, 32),
#     activation='relu',
#     solver='adam',
#     learning_rate_init=0.001,
#     early_stopping=True,
#     random_state=42
# )
#
# mlp.fit(X_train, y_train)
# y_pred = mlp.predict(X_test)
# print(f"MSE: {mean_squared_error(y_test, y_pred):.4f}")
# print(f"R² Score: {r2_score(y_test, y_pred):.4f}")
#
# print('__________________________________________')
# 线性回归
line = LinearRegression()
line.fit(X_train, y_train)
y_pred = line.predict(X_test)

mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print(f"MSE: {mse:.4f}")
print(f"RMSE: {rmse:.4f}")
print(f"MAE: {mae:.4f}")
print(f"R² Score: {r2:.4f}")

# 训练集预测并评估
t_y_pred = regressor.predict(X_train)
# print(t_y_pred)

mse = mean_squared_error(y_train, t_y_pred)
rmse = np.sqrt(mse)
mae = mean_absolute_error(y_train, t_y_pred)
r2 = r2_score(y_train, t_y_pred)

print(f"MSE: {mse:.4f}")
print(f"RMSE: {rmse:.4f}")
print(f"MAE: {mae:.4f}")
print(f"R² Score: {r2:.4f}")
