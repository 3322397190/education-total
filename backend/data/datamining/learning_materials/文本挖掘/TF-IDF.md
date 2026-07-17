# TF-IDF

> **📌 学习目标**：掌握 TF-IDF 文本特征提取原理
> **🎯 难度等级**：⭐⭐ 中等
> **⏱ 预计时间**：25 分钟
> **🔗 前置知识**：数据挖掘基础知识

**一、TF-IDF的定义**

TF-IDF（Term Frequency-Inverse Document Frequency）是词袋模型的改进：

**TF（词频）：**
$$\text{TF}(t,d) = \frac{\text{词t在文档d中出现的次数}}{\text{文档d的总词数}}$$

**IDF（逆文档频率）：**
$$\text{IDF}(t) = \log\left(\frac{\text{总文档数}}{\text{包含词t的文档数} + 1}\right)$$

**TF-IDF：**
$$\text{TF-IDF}(t,d) = \text{TF}(t,d) \times \text{IDF}(t)$$

**二、TF-IDF的效果**

- 在少数文档中出现的词 → IDF高 → 区分度高
- 在所有文档中都出现的词 → IDF低 → 区分度低

```python
from sklearn.feature_extraction.text import TfidfVectorizer

vectorizer = TfidfVectorizer(max_features=1000)
X_tfidf = vectorizer.fit_transform(documents)
```

**三、余弦相似度在文本中的应用**

用余弦相似度衡量文档相似度：

$$\text{cos}(d_1, d_2) = \frac{d_1 \cdot d_2}{||d_1|| \cdot ||d_2||}$$

- 不受文档长度影响
- 适合高维稀疏数据
- 值∈[0,1]（TF-IDF非负）

---

## 💡 学习自测

1. TF-IDF 的核心思想是什么？
2. 在实际数据挖掘项目中如何应用 TF-IDF？
3. 该方法/概念有哪些局限性？如何规避？

## 📚 拓展阅读

- 《数据挖掘：概念与技术》（Jiawei Han）相关章节
- scikit-learn / Python 数据科学生态系统官方文档
