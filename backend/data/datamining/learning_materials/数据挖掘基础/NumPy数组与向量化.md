# NumPy数组与向量化

> **📌 学习目标**：掌握 NumPy数组与向量化 的核心概念、原理与应用
> **🎯 难度等级**：⭐⭐ 中等
> **⏱ 预计时间**：25 分钟
> **🔗 前置知识**：数据挖掘基础知识

**一、NumPy概述**

NumPy（Numerical Python）是Python科学计算的基石，提供了高性能的多维数组对象和丰富的数学函数库。pandas、scikit-learn等高级库都建立在NumPy之上。

**二、ndarray核心概念**

ndarray（N-dimensional array）是NumPy的核心数据结构：

```python
import numpy as np

# 创建数组
arr1 = np.array([1, 2, 3, 4, 5])        # 一维数组
arr2 = np.array([[1, 2], [3, 4]])        # 二维数组
arr3 = np.zeros((3, 4))                  # 全零数组
arr4 = np.ones((2, 3))                   # 全一数组
arr5 = np.arange(0, 10, 2)               # 等差数列
arr6 = np.linspace(0, 1, 5)              # 等间隔数列
```

**三、数组属性**

| 属性 | 说明 |
|------|------|
| `ndarray.shape` | 数组维度（元组） |
| `ndarray.ndim` | 数组维度数 |
| `ndarray.size` | 元素总数 |
| `ndarray.dtype` | 元素数据类型 |

**四、向量化计算**

向量化是NumPy最重要的特性——对数组的操作自动应用到每个元素，无需显式循环：

```python
# 向量化计算（快速）
arr = np.array([1, 2, 3, 4, 5])
arr + 10          # array([11, 12, 13, 14, 15])
arr * 2           # array([2, 4, 6, 8, 10])
np.sqrt(arr)      # array([1., 1.414, 1.732, 2., 2.236])

# 对比：Python原生循环（慢速）
result = [x + 10 for x in [1, 2, 3, 4, 5]]
```

**五、索引与切片**

NumPy支持灵活的索引和切片操作，与Python列表类似但功能更强大：

```python
arr = np.array([[1, 2, 3], [4, 5, 6], [7, 8, 9]])
arr[0, 1]         # 2
arr[:, 0]         # array([1, 4, 7])
arr[1:3, :]       # array([[4, 5, 6], [7, 8, 9]])
```

---

## 💡 学习自测

1. NumPy数组与向量化 的核心思想是什么？
2. 该方法与其他相关技术相比有哪些优势和局限？
3. 在实际项目中应如何应用？

## 📚 拓展阅读

- 《数据挖掘：概念与技术》（Jiawei Han）相关章节
- 相关 Python 库官方文档与开源项目
