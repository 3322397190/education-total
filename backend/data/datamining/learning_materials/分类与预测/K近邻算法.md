# K近邻算法

> **📌 学习目标**：掌握 KNN 距离度量、k 值选择与维度归一化要点
> **🎯 难度等级**：⭐ 入门
> **⏱ 预计时间**：30 分钟
> **🔗 前置知识**：数据预处理


![K近邻算法配图](./svm.png)
## 概述

**K近邻（K-Nearest Neighbors, KNN）** 是一种基于实例的、"懒惰学习"的分类与回归方法。它不进行显式的训练过程，而是直接存储所有训练样本，在预测时计算新样本与所有训练样本的距离，由最近的K个邻居"投票"决定结果。

## 核心思想

一个样本的类别/值由其K个最近邻居决定：

- **分类**：K个邻居中多数类别 = 预测类别
- **回归**：K个邻居的目标值平均 = 预测值

```
新样本 (●) 位于中心：
  K=3: 圈内2个▲、1个■ → 预测为▲
  K=7: 圈内3个▲、4个■ → 预测为■
  (K的选择改变了分类结果!)
```

## 距离度量

### 常用距离

| 名称 | 公式 | 适用场景 |
|------|------|---------|
| 欧氏距离 | \(\sqrt{\sum (x_i - y_i)^2}\) | 通用 |
| 曼哈顿距离 | \(\sum |x_i - y_i|\) | 高维数据 |
| 明可夫斯基距离 | \((\sum |x_i - y_i|^p)^{1/p}\) | p=1曼哈顿, p=2欧氏 |
| 余弦相似度 | \(\frac{x·y}{||x|| \cdot ||y||}\) | 文本/高维稀疏 |
| 汉明距离 | 不同位数 | 二值特征 |

```python
from sklearn.neighbors import KNeighborsClassifier

# p=1: 曼哈顿距离, p=2: 欧氏距离
knn = KNeighborsClassifier(n_neighbors=5, metric='minkowski', p=2)
knn.fit(X_train, y_train)
```

### 距离度量的重要性

**欧氏距离** 对特征量纲敏感 → 必须先做标准化！

```python
from sklearn.preprocessing import StandardScaler
from sklearn.pipeline import Pipeline

pipeline = Pipeline([
    ('scaler', StandardScaler()),
    ('knn', KNeighborsClassifier(n_neighbors=5))
])
```

## 完整Python实现

```python
import numpy as np
from collections import Counter

class SimpleKNN:
    def __init__(self, k=5, metric='euclidean'):
        self.k = k
        self.metric = metric
    
    def fit(self, X, y):
        """KNN不训练，只存储数据"""
        self.X_train = np.array(X)
        self.y_train = np.array(y)
    
    def predict(self, X):
        X = np.array(X)
        return np.array([self._predict_one(x) for x in X])
    
    def _predict_one(self, x):
        # 计算到所有训练样本的距离
        if self.metric == 'euclidean':
            distances = np.sqrt(np.sum((self.X_train - x) ** 2, axis=1))
        elif self.metric == 'manhattan':
            distances = np.sum(np.abs(self.X_train - x), axis=1)
        
        # 找K个最近的邻居
        k_indices = np.argsort(distances)[:self.k]
        k_labels = self.y_train[k_indices]
        
        # 投票
        most_common = Counter(k_labels).most_common(1)
        return most_common[0][0]
    
    def predict_proba(self, X):
        X = np.array(X)
        probas = []
        for x in X:
            distances = np.sqrt(np.sum((self.X_train - x) ** 2, axis=1))
            k_indices = np.argsort(distances)[:self.k]
            k_labels = self.y_train[k_indices]
            counts = Counter(k_labels)
            probas.append({label: count/self.k for label, count in counts.items()})
        return probas

# 使用
knn = SimpleKNN(k=3)
knn.fit(X_train, y_train)
predictions = knn.predict(X_test)
```

## K值的选择

K是最关键的参数，直接影响模型的偏差-方差平衡：

| K值 | 效果 | 风险 |
|-----|------|------|
| K=1 | 决策边界非常复杂 | 过拟合，对噪声敏感 |
| K很小 | 模型复杂，拟合能力强 | 容易过拟合 |
| K很大 | 模型简单，平滑 | 欠拟合，忽略局部模式 |
| K=N | 所有样本同类 | 过于简单 |

### 选择K的实践方法

```python
from sklearn.model_selection import cross_val_score

# 测试不同K值
k_values = range(1, 31)
scores = []

for k in k_values:
    knn = KNeighborsClassifier(n_neighbors=k)
    score = cross_val_score(knn, X_train, y_train, cv=5).mean()
    scores.append(score)

best_k = k_values[np.argmax(scores)]
print(f"最优k值: {best_k}, 准确率: {max(scores):.3f}")

# 可视化
import matplotlib.pyplot as plt
plt.plot(k_values, scores)
plt.xlabel('K')
plt.ylabel('CV Accuracy')
plt.show()
```

**经验法则**：\(K \approx \sqrt{N_{train}}\)（取奇数，避免平票）

## 加权KNN

离得近的邻居贡献更大：

```python
# weights='distance'：按距离的倒数加权
knn = KNeighborsClassifier(n_neighbors=5, weights='distance')
```

## KD树与Ball树（加速搜索）

暴力搜索需要O(N·d)时间，数据量很大时效率低。

| 加速结构 | 原理 | 适用维度 |
|---------|------|---------|
| KD-Tree | 按维度交替划分空间 | d < 20 |
| Ball-Tree | 用超球体划分空间 | d < 100 |
| 暴力搜索 | 线性扫描 | 小数据集 |

```python
# 大模型用KD树加速
knn = KNeighborsClassifier(n_neighbors=5, algorithm='kd_tree')

# 自动选择最优算法
knn = KNeighborsClassifier(n_neighbors=5, algorithm='auto')
```

## 优缺点

| 优点 | 缺点 |
|------|------|
| 简单直观，无需训练 | 预测慢（需要扫描全部训练数据） |
| 天然支持多分类 | 内存消耗大（存储全部训练数据） |
| 对异常值不敏感 | 对不相关特征和噪声敏感 |
| 可以增量学习 | 维度的诅咒：高维时距离失效 |
| 无训练过程，可解释性强 | 需要做特征标准化 |

## 适用场景

| 适合 | 不适合 |
|------|--------|
| 小规模数据集 | 大规模数据集（预测慢） |
| 低维数据 | 高维数据（维度诅咒） |
| 需要快速baseline | 实时性要求极高的场景 |
| 推荐系统（协同过滤） | 特征高度相关 |

## 关键要点

- **必须做特征标准化**，否则量纲大的特征主导距离
- K值选择至关重要：奇数+交叉验证
- 时间复杂度：训练 O(1)，预测 O(N·d)
- 数据量大时用`algorithm='kd_tree'`或`'ball_tree'`加速


---

## 💡 学习自测

1. 说出「K近邻算法」的核心定义和适用场景。
2. 用一段代码或伪代码描述其基本流程。
3. 该方法在工程中有哪些常见踩坑点？如何规避？

## 📚 拓展阅读

- 经典教材《数据挖掘：概念与技术》（Jiawei Han）相关章节
- sklearn / 相应 Python 库官方文档
