# 词袋模型与CountVectorizer

> **📌 学习目标**：掌握 词袋模型与CountVectorizer 的核心概念、原理与应用
> **🎯 难度等级**：⭐⭐ 中等
> **⏱ 预计时间**：25 分钟
> **🔗 前置知识**：数据挖掘基础知识

**一、词袋模型（Bag-of-Words）**

词袋模型的基本思想：
1. 构建所有文档的词汇表
2. 每个文档表示为词汇表长度的向量
3. 每个位置记录对应词在文档中出现的次数

**示例：**
```
文档1："data mining is fun"
文档2："mining data is work"

词汇表：['data', 'mining', 'is', 'fun', 'work']
文档1向量：[1, 1, 1, 1, 0]
文档2向量：[1, 1, 1, 0, 1]
```

**二、CountVectorizer**

```python
from sklearn.feature_extraction.text import CountVectorizer

vectorizer = CountVectorizer(max_features=1000)
X = vectorizer.fit_transform(documents)
print(X.shape)  # (n_documents, n_features)
```

**三、词袋模型的优缺点**

| 优点 | 缺点 |
|------|------|
| 简单 | 丢失词序信息 |
| 效率高 | 忽略语义关系 |
| 适合分类 | 高维稀疏 |
| 可解释 | 同义词无法处理 |

---

## 💡 学习自测

1. 词袋模型与CountVectorizer 的核心思想是什么？
2. 该方法与其他相关技术相比有哪些优势和局限？
3. 在实际项目中应如何应用？

## 📚 拓展阅读

- 《数据挖掘：概念与技术》（Jiawei Han）相关章节
- 相关 Python 库官方文档与开源项目
