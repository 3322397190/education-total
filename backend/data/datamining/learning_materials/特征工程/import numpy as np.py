import numpy as np
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation
from sklearn.datasets import make_blobs
from sklearn.cluster import KMeans

# ================= 1. 环境配置 =================
# 解决中文显示乱码问题
plt.rcParams['font.sans-serif'] = ['SimHei', 'Noto Sans CJK SC', 'Arial Unicode MS'] 
plt.rcParams['axes.unicode_minus'] = False 

# 设置图表样式
plt.style.use('seaborn-v0_8-whitegrid')

# ================= 2. 数据准备 =================
# 生成模拟数据集：3个聚类中心，500个样本
X, y_true = make_blobs(n_samples=500, centers=3, cluster_std=1.0, random_state=42)

# 初始化 KMeans 模型，设置最大迭代次数为 10
kmeans = KMeans(n_clusters=3, max_iter=10, random_state=42, n_init=1)

# 手动触发算法，获取每一步的聚类结果
# labels_: 每次迭代后每个样本的簇标签
# cluster_centers_: 每次迭代后的质心坐标
kmeans.fit(X)
labels_history = kmeans.labels_
centers_history = kmeans.cluster_centers_

# 为了展示初始状态，我们添加一个随机初始化的状态作为第0帧
np.random.seed(42)
initial_centers = X[np.random.choice(X.shape[0], 3, replace=False)]

# 将初始状态拼接到历史记录的最前面
all_centers = np.vstack([initial_centers, centers_history])
# 初始状态时，所有点归为-1（或者根据初始质心算一次距离，这里为了简单展示初始状态点为灰色）
all_labels = np.concatenate([[-1]*len(X), labels_history])

# ================= 3. 动画绘制函数 =================
fig, ax = plt.subplots(figsize=(8, 6))

# 初始化散点图对象
scatter = ax.scatter(X[:, 0], X[:, 1], c='gray', s=30, alpha=0.6, edgecolors='w')
# 初始化质心散点图对象
centroids = ax.scatter(all_centers[0][:, 0], all_centers[0][:, 1], c='red', marker='X', s=200, edgecolors='black', linewidths=1.5)

# 设置坐标轴范围
ax.set_xlim(X[:, 0].min() - 2, X[:, 0].max() + 2)
ax.set_ylim(X[:, 1].min() - 2, X[:, 1].max() + 2)
ax.set_xlabel('特征维度 X1')
ax.set_ylabel('特征维度 X2')

# 定义每一帧的更新逻辑
def update(frame):
    # 更新样本颜色
    if frame == 0:
        scatter.set_array(np.full(len(X), -1)) # 初始状态灰色
        ax.set_title(f'K-means 聚类动画演示\n初始状态：随机选择质心')
    else:
        scatter.set_array(all_labels[frame])
        ax.set_title(f'K-means 聚类动画演示\n第 {frame} 次迭代')
    
    # 更新质心位置
    centroids.set_offsets(all_centers[frame])
    return scatter, centroids

# ================= 4. 生成并保存动画 =================
# 创建动画对象，frames 数量等于迭代次数 + 1（包含初始状态）
ani = FuncAnimation(fig, update, frames=len(all_centers), interval=1000, blit=True)

# 保存为 GIF 动画（方便在 PPT 或网页中展示）
# 需要安装 Pillow: pip install Pillow
ani.save('kmeans_animation.gif', writer='pillow', fps=1)

# 在 Jupyter Notebook 中可以直接显示，或者使用 plt.show() 在本地窗口播放
plt.show()