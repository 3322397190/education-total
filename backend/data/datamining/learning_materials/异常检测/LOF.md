# LOF

> **📌 学习目标**：掌握 LOF 的核心概念、原理与应用
> **🎯 难度等级**：⭐⭐ 中等
> **⏱ 预计时间**：25 分钟
> **🔗 前置知识**：数据挖掘基础知识

**一、LOF的基本思想**

LOF（Local Outlier Factor）衡量一个点的“局部异常程度”：

> 一个点的局部密度与其k个邻居的局部密度相比越低，越可能是异常。

**二、LOF的核心概念**

**1. k-距离（k-distance）**
- 点p到第k个最近邻的距离

**2. 可达距离（Reachability Distance）**
- rd_k(p, o) = max(k-distance(o), distance(p, o))

**3. 局部可达密度（LRD）**
- LRD_k(p) = 1 / (平均可达距离)

**4. LOF值**
- LOF_k(p) = LRD_k(p)的平均值 / LRD_k(p)

**三、LOF值的解读**

| LOF值 | 含义 |
|-------|------|
| ≈1 | 与邻居密度相似（正常） |
| >1 | 密度低于邻居（可能是异常） |
| >>1 | 很可能是异常 |

```python
from sklearn.neighbors import LocalOutlierFactor

lof = LocalOutlierFactor(n_neighbors=20, contamination=0.05)
anomaly_labels = lof.fit_predict(X)
anomaly_scores = -lof.negative_outlier_factor_
```

**四、LOF的优势与局限**

| 优点 | 缺点 |
|------|------|
| 可检测局部异常 | 对k值敏感 |
| 适应不同密度区域 | 计算量大 |
| 不需要分布假设 | 高维数据效果下降 |

---

## 💡 学习自测

1. LOF 的核心思想是什么？
2. 该方法与其他相关技术相比有哪些优势和局限？
3. 在实际项目中应如何应用？

## 📚 拓展阅读

- 《数据挖掘：概念与技术》（Jiawei Han）相关章节
- 相关 Python 库官方文档与开源项目
