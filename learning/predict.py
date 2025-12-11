from sklearn.linear_model import LinearRegression
from sklearn.tree import DecisionTreeRegressor
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.metrics import mean_squared_error, mean_absolute_error, r2_score
import numpy as np
import pandas as pd

data = pd.read_csv("books3.csv")
# 查看数据集结构
# data.shape
col_cate = ['channel', 'category', 'state']  # 分类特征
col_num = ['word_count', 'reading_count', 'popularity_value']  # 连续（数值）特征

# one-hot编码方式
r1 = pd.get_dummies(data[col_cate])
new_df = pd.concat((data[col_num], r1), axis=1)
# print(new_df)
# print(data['rating'])

X = new_df.iloc[:, 0:106].values
y = data['rating'].values

# print(X)

# 划分训练集和测试集
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.05, random_state=2021)

print("决策树回归")

# 训练模型
regressor = DecisionTreeRegressor(
    max_depth=None,
    min_samples_split=2,
    min_samples_leaf=10,
    max_features=None,
)

regressor.fit(X_train, y_train)

# 预测并评估
y_pred = regressor.predict(X_test)
# print(y_pred)

mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
mae = mean_absolute_error(y_test, y_pred)
r2 = r2_score(y_test, y_pred)

print("测试集")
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

print("训练集")
print(f"MSE: {mse:.4f}")
print(f"RMSE: {rmse:.4f}")
print(f"MAE: {mae:.4f}")
print(f"R² Score: {r2:.4f}")


# 假设我们有以下新数据（你需要根据实际情况修改这些值）
new_sample = {
    'word_count': 50000,       # 数值特征
    'reading_count': 2000,     # 数值特征
    'popularity_value': 75,    # 数值特征
    'channel': '男生原创',    # 分类特征（需要与训练数据中的类别一致）
    'category': '东方玄幻',     # 分类特征
    'state': '连载中'       # 分类特征
}

# 将新数据转换为模型需要的格式
# 首先创建数值特征部分
# 1. 提取数值特征
num_features = np.array([
    new_sample['word_count'],
    new_sample['reading_count'],
    new_sample['popularity_value']
]).reshape(1, -1)

# 2. 对分类特征进行 one-hot 编码
temp_df = pd.DataFrame([new_sample])
cate_encoded = pd.get_dummies(temp_df[col_cate])

# 3. 确保 one-hot 编码的列与训练时一致（避免碎片化）
# 获取训练时所有的 one-hot 列
all_one_hot_columns = new_df.columns.drop(col_num).tolist()

# 使用 reindex 补全缺失的列（代替逐列添加）
cate_encoded = cate_encoded.reindex(columns=all_one_hot_columns, fill_value=0)

# 4. 合并数值特征和分类特征
X_new = np.concatenate([num_features, cate_encoded.values], axis=1)

# 5. 进行预测
predicted_rating = regressor.predict(X_new)
print(f"预测评分: {predicted_rating[0]:.2f}")
print('______________________________________________')
# 训练随机森林模型
# print("随机森林回归")
# rf = RandomForestRegressor(
#     n_estimators=100,
#     max_depth=5,
#     max_features='sqrt',
#     random_state=42
# )
# rf.fit(X_train, y_train)
#
# # 预测并评估
# y_pred = rf.predict(X_test)
#
# mse = mean_squared_error(y_test, y_pred)
# rmse = np.sqrt(mse)
# mae = mean_absolute_error(y_test, y_pred)
# r2 = r2_score(y_test, y_pred)
# print("测试集")
# print(f"MSE: {mse:.4f}")
# print(f"RMSE: {rmse:.4f}")
# print(f"MAE: {mae:.4f}")
# print(f"R² Score: {r2:.4f}")
#
# # 训练集预测并评估
# t_y_pred = rf.predict(X_train)
#
# mse = mean_squared_error(y_train, t_y_pred)
# rmse = np.sqrt(mse)
# mae = mean_absolute_error(y_train, t_y_pred)
# r2 = r2_score(y_train, t_y_pred)
# print("训练集")
# print(f"MSE: {mse:.4f}")
# print(f"RMSE: {rmse:.4f}")
# print(f"MAE: {mae:.4f}")
# print(f"R² Score: {r2:.4f}")
#
# print('_________________________________________________________________')
# # 支持向量回归（SVR）
# from sklearn.svm import SVR
# from sklearn.pipeline import make_pipeline
# from sklearn.preprocessing import StandardScaler
#
# print("支持向量回归（SVR）")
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
#
# mse = mean_squared_error(y_test, y_pred)
# rmse = np.sqrt(mse)
# mae = mean_absolute_error(y_test, y_pred)
# r2 = r2_score(y_test, y_pred)
# print("测试集")
# print(f"MSE: {mse:.4f}")
# print(f"RMSE: {rmse:.4f}")
# print(f"MAE: {mae:.4f}")
# print(f"R² Score: {r2:.4f}")
#
# # 训练集预测并评估
# t_y_pred = svr.predict(X_train)
#
# mse = mean_squared_error(y_train, t_y_pred)
# rmse = np.sqrt(mse)
# mae = mean_absolute_error(y_train, t_y_pred)
# r2 = r2_score(y_train, t_y_pred)
# print("训练集")
# print(f"MSE: {mse:.4f}")
# print(f"RMSE: {rmse:.4f}")
# print(f"MAE: {mae:.4f}")
# print(f"R² Score: {r2:.4f}")
#
# print('_______________________________________________________')
# # K近邻回归
# print("K近邻回归")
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
#
# mse = mean_squared_error(y_test, y_pred)
# rmse = np.sqrt(mse)
# mae = mean_absolute_error(y_test, y_pred)
# r2 = r2_score(y_test, y_pred)
# print("测试集")
# print(f"MSE: {mse:.4f}")
# print(f"RMSE: {rmse:.4f}")
# print(f"MAE: {mae:.4f}")
# print(f"R² Score: {r2:.4f}")
#
# # 训练集预测并评估
# t_y_pred = knn.predict(X_train)
#
# mse = mean_squared_error(y_train, t_y_pred)
# rmse = np.sqrt(mse)
# mae = mean_absolute_error(y_train, t_y_pred)
# r2 = r2_score(y_train, t_y_pred)
# print("训练集")
# print(f"MSE: {mse:.4f}")
# print(f"RMSE: {rmse:.4f}")
# print(f"MAE: {mae:.4f}")
# print(f"R² Score: {r2:.4f}")
#
# print('__________________________________________________________')
# # 神经网络
# # 简单MLP
# print("MLP")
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
#
# mse = mean_squared_error(y_test, y_pred)
# rmse = np.sqrt(mse)
# mae = mean_absolute_error(y_test, y_pred)
# r2 = r2_score(y_test, y_pred)
# print("测试集")
# print(f"MSE: {mse:.4f}")
# print(f"RMSE: {rmse:.4f}")
# print(f"MAE: {mae:.4f}")
# print(f"R² Score: {r2:.4f}")
#
# # 训练集预测并评估
# t_y_pred = mlp.predict(X_train)
#
# mse = mean_squared_error(y_train, t_y_pred)
# rmse = np.sqrt(mse)
# mae = mean_absolute_error(y_train, t_y_pred)
# r2 = r2_score(y_train, t_y_pred)
# print("训练集")
# print(f"MSE: {mse:.4f}")
# print(f"RMSE: {rmse:.4f}")
# print(f"MAE: {mae:.4f}")
# print(f"R² Score: {r2:.4f}")
#
# print('__________________________________________')
# # 线性回归
# print("线性回归")
# line = LinearRegression()
# line.fit(X_train, y_train)
# y_pred = line.predict(X_test)
#
# mse = mean_squared_error(y_test, y_pred)
# rmse = np.sqrt(mse)
# mae = mean_absolute_error(y_test, y_pred)
# r2 = r2_score(y_test, y_pred)
# print("测试集")
# print(f"MSE: {mse:.4f}")
# print(f"RMSE: {rmse:.4f}")
# print(f"MAE: {mae:.4f}")
# print(f"R² Score: {r2:.4f}")
#
# # 训练集预测并评估
# t_y_pred = line.predict(X_train)
#
# mse = mean_squared_error(y_train, t_y_pred)
# rmse = np.sqrt(mse)
# mae = mean_absolute_error(y_train, t_y_pred)
# r2 = r2_score(y_train, t_y_pred)
# print("训练集")
# print(f"MSE: {mse:.4f}")
# print(f"RMSE: {rmse:.4f}")
# print(f"MAE: {mae:.4f}")
# print(f"R² Score: {r2:.4f}")
