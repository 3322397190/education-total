# Gradient Boosting与GBDT

> **📌 学习目标**：掌握 Gradient Boosting与GBDT 的核心概念、原理与应用
> **🎯 难度等级**：⭐⭐ 中等
> **⏱ 预计时间**：25 分钟
> **🔗 前置知识**：数据挖掘基础知识

**一、Gradient Boosting的基本思想**

Gradient Boosting将Boosting视为一个梯度优化问题：

**核心思路：** 每一步训练的模型拟合当前损失函数关于预测值的负梯度方向。

**与AdaBoost的区别：**
- AdaBoost：调整样本权重
- Gradient Boosting：拟合损失函数的负梯度（残差）

**二、GBDT（Gradient Boosting Decision Tree）**

GBDT使用决策树作为基模型的Gradient Boosting：

**训练过程：**

1. 初始化模型（常数预测值）
2. 对每轮迭代：
   a. 计算当前模型预测值的负梯度（残差）
   b. 用决策树拟合残差
   c. 更新模型：F_m(x) = F_{m-1}(x) + η · h_m(x)

**三、GBDT的关键超参数**

| 参数 | 说明 | 影响 |
|------|------|------|
| n_estimators | 树的数量 | 越多，拟合能力越强 |
| learning_rate（η） | 学习率 | 越小，需要越多树 |
| max_depth | 树的最大深度 | 控制基模型复杂度 |
| subsample | 样本采样比例 | 增加随机性，防过拟合 |

**四、GBDT的优势与局限**

| 优势 | 局限 |
|------|------|
| 预测精度高 | 训练是串行的 |
| 可处理混合类型特征 | 容易过拟合（需调参） |
| 特征重要性可解释 | 训练时间长 |
| 支持多种损失函数 | 对参数敏感 |

**五、主流GBDT实现**

| 实现 | 特点 |
|------|------|
| XGBoost | 正则化、并行化、稀疏处理 |
| LightGBM | 基于直方图的快速训练 |
| CatBoost | 类别特征自动编码 |

---

## 💡 学习自测

1. Gradient Boosting与GBDT 的核心思想是什么？
2. 该方法与其他相关技术相比有哪些优势和局限？
3. 在实际项目中应如何应用？

## 📚 拓展阅读

- 《数据挖掘：概念与技术》（Jiawei Han）相关章节
- 相关 Python 库官方文档与开源项目
