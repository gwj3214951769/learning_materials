







import pandas as pd
from category_encoders import TargetEncoder
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.tree import DecisionTreeRegressor

# 数据加载与预处理
data = pd.read_csv("books3.csv")
col_cate = ['channel', 'category', 'state']
col_num = ['word_count', 'rating', 'reading_count', 'popularity_value']
data = data[['channel', 'category', 'state', 'word_count', 'reading_count', 'popularity_value', 'rating']]

# 目标编码高基数特征
encoder = TargetEncoder(cols=data[col_cate])
X = data.drop('rating', axis=1)
y = data['rating']
X_encoded = encoder.fit_transform(X, y)
# print(encoder)
# 划分训练集和测试集
X_train, X_test, y_train, y_test = train_test_split(X_encoded, y, test_size=0.05, random_state=2021)
print(X_encoded)
# 使用随机森林
model = RandomForestRegressor(
    max_depth=None,
    min_samples_split=2,
    min_samples_leaf=10,
    max_features=None,
    # n_estimators=200,
    # max_depth=10,
    # min_samples_leaf=10,
    # max_features='sqrt',
    random_state=2021
)
model.fit(X_train, y_train)

# 评估
y_pred = model.predict(X_test)
print(f"测试集R²: {r2_score(y_test, y_pred):.3f}")

t_y_pred = model.predict(X_train)
print(f"训练集R²: {r2_score(y_train, t_y_pred):.3f}")
# 交叉验证
cv_scores = cross_val_score(model, X_encoded, y, cv=5, scoring='r2')
print(f"交叉验证R²: {cv_scores.mean():.3f} (±{cv_scores.std():.3f})")
#---------------------------------------------------------------------------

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
r2 = r2_score(y_test, y_pred)

# print(f"MSE: {mse:.4f}")
# print(f"RMSE: {rmse:.4f}")
# print(f"MAE: {mae:.4f}")
print(f"R² Score: {r2:.4f}")

# 训练集预测并评估
t_y_pred = regressor.predict(X_train)
# print(t_y_pred)

# mse = mean_squared_error(y_train, t_y_pred)
# rmse = np.sqrt(mse)
# mae = mean_absolute_error(y_train, t_y_pred)
r2 = r2_score(y_train, t_y_pred)

# print(f"MSE: {mse:.4f}")
# print(f"RMSE: {rmse:.4f}")
# print(f"MAE: {mae:.4f}")
print(f"R² Score: {r2:.4f}")









# 新增库导入
import seaborn as sns
import matplotlib.pyplot as plt

# 合并编码后的特征和目标变量
data_encoded = X_encoded.copy()
data_encoded["rating"] = y

# 计算相关系数矩阵
corr_matrix = data_encoded.corr()

# 绘制热力图
plt.figure(figsize=(10, 8))
sns.heatmap(
    corr_matrix,
    annot=True,
    cmap="coolwarm",
    fmt=".2f",
    linewidths=0.5
)
plt.title("Feature Correlation Heatmap")
plt.xticks(rotation=45, ha="right")  # 旋转x轴标签
plt.tight_layout()  # 调整布局
plt.show()