# Voting与Stacking

> **📌 学习目标**：掌握 Voting与Stacking 的核心概念、原理与应用
> **🎯 难度等级**：⭐⭐ 中等
> **⏱ 预计时间**：25 分钟
> **🔗 前置知识**：数据挖掘基础知识

**一、Voting（投票法）**

Voting是集成学习中最简单的方法：

**硬投票（Hard Voting）：**
- 每个基模型独立投票
- 得票最多的类别为最终预测

**软投票（Soft Voting）：**
- 每个基模型输出概率
- 平均概率最高的类别为最终预测

```python
from sklearn.ensemble import VotingClassifier

voting = VotingClassifier([
    ('lr', LogisticRegression()),
    ('dt', DecisionTreeClassifier()),
    ('svm', SVC(probability=True))
], voting='soft')
```

**二、Stacking（堆叠法）**

Stacking使用两层结构：

1. **第一层（基模型）** ：用训练数据训练多个基模型
2. **第二层（元模型）** ：用基模型的输出作为特征训练元模型

```
         原始数据
            ↓
    ┌───────┼───────┐
    ↓       ↓       ↓
  模型1    模型2    模型3
    ↓       ↓       ↓
    └───────┼───────┘
            ↓
         元模型
            ↓
          预测
```

```python
from sklearn.ensemble import StackingClassifier

stacking = StackingClassifier([
    ('lr', LogisticRegression()),
    ('dt', DecisionTreeClassifier()),
    ('svm', SVC(probability=True))
], final_estimator=LogisticRegression())
```

**三、Stacking的注意事项**

| 注意事项 | 说明 |
|----------|------|
| 数据泄漏 | 必须使用交叉验证生成基模型预测 |
| 过拟合 | 元模型应简单（如逻辑回归） |
| 多样性 | 基模型应尽可能不同 |

---

## 💡 学习自测

1. Voting与Stacking 的核心思想是什么？
2. 该方法与其他相关技术相比有哪些优势和局限？
3. 在实际项目中应如何应用？

## 📚 拓展阅读

- 《数据挖掘：概念与技术》（Jiawei Han）相关章节
- 相关 Python 库官方文档与开源项目
