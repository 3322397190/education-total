# Silhouette、DB、CH、ARI与NMI

> **📌 学习目标**：掌握 Silhouette、DB、CH、ARI与NMI 的核心概念、原理与应用
> **🎯 难度等级**：⭐⭐ 中等
> **⏱ 预计时间**：25 分钟
> **🔗 前置知识**：数据挖掘基础知识

**一、轮廓系数（Silhouette）**

$$s(i) = \frac{b(i) - a(i)}{\max(a(i), b(i))}$$

- **a(i)**：到同簇点的平均距离
- **b(i)**：到最近其他簇的平均距离

**整体解释：**
- s ∈ [-1, 1]
- 正值越大越好
- 负值表示可能分错

**二、DB指数（Davies-Bouldin Index）**

$$\text{DB} = \frac{1}{K} \sum_{i=1}^{K} \max_{j \neq i} \frac{\sigma_i + \sigma_j}{d(\mu_i, \mu_j)}$$

- σ_i：簇i的散度（到质心的平均距离）
- 越小越好

**三、CH指数（Calinski-Harabasz Index）**

$$\text{CH} = \frac{\text{BSS}/(K-1)}{\text{WSS}/(n-K)}$$

- BSS：簇间平方和
- WSS：簇内平方和
- 越大越好

**四、ARI（Adjusted Rand Index）**

- 兰德指数的调整版本
- 范围[-1, 1]
- 1：完全一致
- 0：随机一致
- 需要真实标签

**五、NMI（Normalized Mutual Information）**

- 归一化互信息
- 范围[0, 1]
- 衡量聚类结果与真实标签的一致性
- 需要真实标签

---

## 💡 学习自测

1. Silhouette、DB、CH、ARI与NMI 的核心思想是什么？
2. 该方法与其他相关技术相比有哪些优势和局限？
3. 在实际项目中应如何应用？

## 📚 拓展阅读

- 《数据挖掘：概念与技术》（Jiawei Han）相关章节
- 相关 Python 库官方文档与开源项目
