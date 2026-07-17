# Matplotlib可视化

> **📌 学习目标**：掌握 Matplotlib可视化 的核心概念、原理与应用
> **🎯 难度等级**：⭐⭐ 中等
> **⏱ 预计时间**：25 分钟
> **🔗 前置知识**：数据挖掘基础知识

**一、Matplotlib基础**

Matplotlib是Python最基础的可视化库，提供了Matlab风格的绘图接口：

```python
import matplotlib.pyplot as plt

# 基本绘图流程
plt.figure(figsize=(10, 6))              # 创建画布
plt.plot(x, y, label='数据')              # 绘制图形
plt.xlabel('X轴标签')                     # 添加标签
plt.ylabel('Y轴标签')
plt.title('图表标题')
plt.legend()                             # 添加图例
plt.show()                               # 显示图形
```

**二、常用图表类型**

| 图表类型 | 函数 | 适用场景 |
|----------|------|----------|
| 折线图 | `plt.plot()` | 趋势变化 |
| 柱状图 | `plt.bar()` | 类别比较 |
| 散点图 | `plt.scatter()` | 双变量关系 |
| 直方图 | `plt.hist()` | 数据分布 |
| 箱线图 | `plt.boxplot()` | 统计描述 |

**三、子图与布局**

```python
# 创建子图
fig, axes = plt.subplots(2, 2, figsize=(12, 8))
axes[0, 0].plot(x1, y1)
axes[0, 1].scatter(x2, y2)
axes[1, 0].bar(categories, values)
axes[1, 1].hist(data)
```

**四、seaborn增强可视化**

seaborn基于Matplotlib构建，提供更美观的统计图表：

```python
import seaborn as sns

sns.heatmap(correlation_matrix, annot=True)  # 热力图
sns.pairplot(df)                              # 配对图
sns.boxplot(x='city', y='salary', data=df)    # 分组箱线图
```

---

## 💡 学习自测

1. Matplotlib可视化 的核心思想是什么？
2. 该方法与其他相关技术相比有哪些优势和局限？
3. 在实际项目中应如何应用？

## 📚 拓展阅读

- 《数据挖掘：概念与技术》（Jiawei Han）相关章节
- 相关 Python 库官方文档与开源项目
