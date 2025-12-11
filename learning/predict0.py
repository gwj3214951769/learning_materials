import pandas as pd
from category_encoders import TargetEncoder
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split, cross_val_score
from sklearn.metrics import mean_squared_error, r2_score
from sklearn.tree import DecisionTreeRegressor

# 数据加载与预处理
data = pd.read_csv("books3.csv")
col_cate = ['channel', 'category', 'state', 'book_name', 'author']
col_num = ['word_count', 'rating', 'reading_count', 'popularity_value']
data = data[['channel', 'category', 'state', 'book_name', 'author', 'word_count', 'reading_count', 'popularity_value', 'rating']]

# 目标编码高基数特征
encoder = TargetEncoder(cols=data[col_cate])
X = data.drop('rating', axis=1)
y = data['rating']
X_encoded = encoder.fit_transform(X, y)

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