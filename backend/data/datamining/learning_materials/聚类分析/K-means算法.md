# K-means算法

> **📌 学习目标**：掌握 K-means 迭代过程与 k 值选择
> **🎯 难度等级**：⭐⭐ 中等
> **⏱ 预计时间**：25 分钟
> **🔗 前置知识**：数据挖掘基础知识

**一、K-means算法流程**

```python
def kmeans(data, k):
    # 1. 初始化：随机选择k个点作为初始质心
    centroids = random_sample(data, k)
    
    while True:
        # 2. 分配：将每个点指派到最近的质心
        clusters = assign_points(data, centroids)
        
        # 3. 更新：重新计算每个簇的质心
        new_centroids = compute_centroids(clusters)
        
        # 4. 检查收敛：质心是否变化
        if centroids == new_centroids:
            break
        centroids = new_centroids
    
    return clusters, centroids
```

**二、质心的计算**

对于欧氏距离，质心是簇中所有点的均值：

$$\mu_k = \frac{1}{|C_k|} \sum_{x \in C_k} x$$

对于曼哈顿距离，质心是中位数（每个维度的中位数）。

**三、K-means的收敛性**

- K-means保证收敛到局部最优
- 每次迭代SSE（误差平方和）单调递减
- 但不保证收敛到全局最优

**四、K-means的时间复杂度**

$$O(n \times K \times I \times d)$$

其中：
- n：样本数
- K：簇数
- I：迭代次数
- d：维度

---

## 💡 学习自测

1. K-means算法 的核心思想是什么？
2. 在实际数据挖掘项目中如何应用 K-means算法？
3. 该方法/概念有哪些局限性？如何规避？

## 📚 拓展阅读

- 《数据挖掘：概念与技术》（Jiawei Han）相关章节
- scikit-learn / Python 数据科学生态系统官方文档
