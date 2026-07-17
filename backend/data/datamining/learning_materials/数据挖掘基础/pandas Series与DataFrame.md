# pandas Series与DataFrame

> **📌 学习目标**：掌握 pandas Series与DataFrame 的核心概念、原理与应用
> **🎯 难度等级**：⭐⭐ 中等
> **⏱ 预计时间**：25 分钟
> **🔗 前置知识**：数据挖掘基础知识

**一、pandas概述**

pandas是Python数据分析最核心的库之一，提供了两种主要数据结构——Series和DataFrame。pandas的设计灵感来自R语言的数据框，在数据清洗、转换、聚合等方面非常高效。

**二、Series——一维带标签数组**

Series是一维的带标签（索引）数组，可以存储任意类型的数据：

```python
import pandas as pd

# 从列表创建
s1 = pd.Series([10, 20, 30, 40])
# 0    10
# 1    20
# 2    30
# 3    40
# dtype: int64

# 自定义索引
s2 = pd.Series([10, 20, 30], index=['a', 'b', 'c'])
# a    10
# b    20
# c    30

# 从字典创建
s3 = pd.Series({'a': 10, 'b': 20, 'c': 30})
```

**三、DataFrame——二维表格型结构**

DataFrame是pandas中最常用的数据结构，类似于Excel表格或SQL表：

```python
# 从字典创建
df = pd.DataFrame({
    'name': ['Alice', 'Bob', 'Charlie'],
    'age': [25, 30, 35],
    'city': ['Beijing', 'Shanghai', 'Guangzhou']
})

# 查看数据
df.head()          # 查看前5行
df.info()          # 查看数据信息
df.describe()      # 统计描述
```

**四、DataFrame的核心组成**

- **行（row）** ：每个观测样本，有索引（index）标识
- **列（column）** ：每个属性/特征，有列名（columns）标识
- **值（values）** ：二维数组存储实际数据

---

## 💡 学习自测

1. pandas Series与DataFrame 的核心思想是什么？
2. 该方法与其他相关技术相比有哪些优势和局限？
3. 在实际项目中应如何应用？

## 📚 拓展阅读

- 《数据挖掘：概念与技术》（Jiawei Han）相关章节
- 相关 Python 库官方文档与开源项目
