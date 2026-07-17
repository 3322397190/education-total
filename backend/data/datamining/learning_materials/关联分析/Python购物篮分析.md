# Python购物篮分析

> **📌 学习目标**：掌握 Python购物篮分析 的核心概念、原理与应用
> **🎯 难度等级**：⭐⭐ 中等
> **⏱ 预计时间**：25 分钟
> **🔗 前置知识**：数据挖掘基础知识

**一、购物篮分析的目标**

分析顾客购买模式，发现频繁一起购买的商品组合。

**二、数据准备**

```python
import pandas as pd
from mlxtend.frequent_patterns import apriori, association_rules

# 原始数据：每行一个事务，每列一个商品（二元）
df = pd.read_csv('basket_data.csv')
df.head()
```

| Transaction | Bread | Milk | Diaper | Beer | Eggs |
|-------------|-------|------|--------|------|------|
| T1 | 1 | 1 | 0 | 0 | 1 |
| T2 | 0 | 1 | 1 | 1 | 0 |
| T3 | 1 | 0 | 1 | 1 | 0 |
| T4 | 1 | 1 | 1 | 1 | 0 |
| T5 | 1 | 0 | 0 | 0 | 1 |

**三、挖掘频繁项集**

```python
from mlxtend.frequent_patterns import apriori

# 挖掘频繁项集（支持度≥2%）
frequent_itemsets = apriori(
    df, 
    min_support=0.02, 
    use_colnames=True
)
print(frequent_itemsets)
```

**四、生成关联规则**

```python
from mlxtend.frequent_patterns import association_rules

# 生成规则（置信度≥50%）
rules = association_rules(
    frequent_itemsets,
    metric="confidence",
    min_threshold=0.5
)

# 按提升度排序
rules_sorted = rules.sort_values('lift', ascending=False)
print(rules_sorted[['antecedents', 'consequents', 'support', 'confidence', 'lift']])
```

**五、业务解读**

| 规则 | 支持度 | 置信度 | 提升度 | 业务含义 |
|------|--------|--------|--------|----------|
| {面包}→{牛奶} | 3% | 65% | 1.8 | 买面包的人65%买牛奶 |
| {啤酒}→{尿布} | 2.5% | 80% | 2.1 | 强关联，可交叉促销 |

---

## 💡 学习自测

1. Python购物篮分析 的核心思想是什么？
2. 该方法与其他相关技术相比有哪些优势和局限？
3. 在实际项目中应如何应用？

## 📚 拓展阅读

- 《数据挖掘：概念与技术》（Jiawei Han）相关章节
- 相关 Python 库官方文档与开源项目
