# 主题模型LDA

> **📌 学习目标**：理解 LDA 主题建模的概率图模型与训练
> **🎯 难度等级**：⭐⭐⭐ 进阶
> **⏱ 预计时间**：40 分钟
> **🔗 前置知识**：TF-IDF


![主题模型LDA配图](./lda.png)
## 概述

**LDA（Latent Dirichlet Allocation，隐含狄利克雷分配）** 是最经典的**概率主题模型**。它假设每篇文档由多个主题混合而成，每个主题由一组词的概率分布表示。LDA能从大量文档中自动发现隐藏的主题结构。

## 核心思想

```
每篇文档 = 若干主题的混合（主题分布θ）
每个主题 = 若干词的概率分布（词分布φ）

文档 → 以一定概率属于各主题
主题 → 以一定概率生成各词
```

### 生成过程（启发式理解）

```
写一篇关于"数据挖掘"的文档：
1. 选择主题分布：60%机器学习 + 30%数据 + 10%应用
2. 对于文档中的每个词：
   a. 先按主题分布选一个主题（如"机器学习"）
   b. 再从该主题的词分布中选一个词（如"聚类"）
   c. 重复...
```

## 数学形式

LDA假设以下生成过程：

1. 对于每个主题k，从Dirichlet分布中抽取词分布 φ_k ~ Dir(β)
2. 对于每篇文档d：
   - 从Dirichlet分布中抽取主题分布 θ_d ~ Dir(α)
   - 对于文档中的每个词：
     - 选择主题 z ~ Multinomial(θ_d)
     - 选择词 w ~ Multinomial(φ_z)

**两个关键超参数**：

| 参数 | 含义 | 小的效果 | 大的效果 |
|------|------|---------|---------|
| α | 文档-主题分布的浓度 | 每篇文档主题更集中 | 每篇文档主题更混合 |
| β | 主题-词分布的浓度 | 每个主题词更集中 | 每个主题词更多样 |

## Python实现

```python
from sklearn.decomposition import LatentDirichletAllocation
from sklearn.feature_extraction.text import CountVectorizer

documents = [
    "数据挖掘是从大量数据中发现有用模式的过程",
    "机器学习是人工智能的一个分支",
    "聚类分析是无监督学习的典型方法",
    "分类问题是监督学习的核心任务",
    "数据预处理包括数据清洗和数据变换",
]

# Step 1: 文档 → 词频矩阵（LDA需要原始计数，不是TF-IDF）
vectorizer = CountVectorizer(max_features=100, min_df=1)
X_counts = vectorizer.fit_transform(documents)

# Step 2: 训练LDA
n_topics = 3
lda = LatentDirichletAllocation(
    n_components=n_topics,     # 主题数
    max_iter=20,
    learning_method='batch',
    random_state=42,
    doc_topic_prior=0.1,       # α（越小主题越集中）
    topic_word_prior=0.01      # β（越小词越集中）
)
lda.fit(X_counts)

# Step 3: 查看每个主题的关键词
feature_names = vectorizer.get_feature_names_out()

def print_top_words(model, feature_names, n_top_words=5):
    for topic_idx, topic in enumerate(model.components_):
        top_indices = topic.argsort()[:-n_top_words-1:-1]
        top_words = [feature_names[i] for i in top_indices]
        print(f"Topic {topic_idx}: {' '.join(top_words)}")

print_top_words(lda, feature_names)

# Step 4: 查看每篇文档的主题分布
doc_topic_dist = lda.transform(X_counts)
for i, dist in enumerate(doc_topic_dist):
    top_topic = dist.argmax()
    print(f"Doc {i} → Topic {top_topic} ({dist[top_topic]:.2f})")
```

## 使用gensim（更专业的LDA）

```python
import gensim
from gensim import corpora

# 分词
texts = [doc.split() for doc in documents]

# 创建词典
dictionary = corpora.Dictionary(texts)

# 创建词袋表示
corpus = [dictionary.doc2bow(text) for text in texts]

# 训练LDA
lda_model = gensim.models.LdaModel(
    corpus=corpus,
    id2word=dictionary,
    num_topics=3,
    passes=10,
    alpha='auto',
    random_state=42
)

# 查看主题
for topic_id, topic_words in lda_model.print_topics():
    print(f"Topic {topic_id}: {topic_words}")

# 新文档的主题分布
new_doc = "机器学习包括监督学习和无监督学习".split()
new_bow = dictionary.doc2bow(new_doc)
topic_dist = lda_model.get_document_topics(new_bow)
print(f"新文档主题: {topic_dist}")
```

## 如何选择主题数K

### 困惑度（Perplexity）

越低越好（但容易过拟合）：

```python
# 计算不同K的困惑度
perplexities = []
for k in range(2, 10):
    lda = LatentDirichletAllocation(n_components=k, random_state=42)
    lda.fit(X_counts)
    perplexities.append(lda.perplexity(X_counts))
```

### 一致性得分（Coherence Score）

越高越好，通过词共现评估主题质量：

```python
from gensim.models.coherencemodel import CoherenceModel

coherence_scores = []
for k in range(2, 10):
    lda = gensim.models.LdaModel(
        corpus=corpus, id2word=dictionary,
        num_topics=k, passes=10, random_state=42
    )
    coherence = CoherenceModel(
        model=lda, texts=texts,
        dictionary=dictionary, coherence='c_v'
    ).get_coherence()
    coherence_scores.append(coherence)

best_k = range(2, 10)[np.argmax(coherence_scores)]
print(f"最佳主题数: {best_k}")
```

## 主题可视化：pyLDAvis

```python
import pyLDAvis.gensim_models as gensimvis
import pyLDAvis

vis_data = gensimvis.prepare(lda_model, corpus, dictionary)
pyLDAvis.save_html(vis_data, 'lda_visualization.html')
```

交互式可视化可以：
- 查看每个主题的关键词
- 主题之间的距离（用气泡表示）
- 点击主题查看详细词分布

## LDA的应用场景

| 应用 | 描述 |
|------|------|
| 新闻主题分类 | 自动将新闻归类为政治/体育/科技等 |
| 用户评论分析 | 发现用户讨论的主要话题 |
| 文献主题挖掘 | 分析学术论文的研究方向分布 |
| 推荐系统 | 基于用户-主题偏好做推荐 |

## LDA的局限性

1. **词袋假设**：忽略词序和上下文
2. **需要预设主题数K**：如何选K是难题
3. **对短文本效果差**：短文本主题信号太少
4. **主题可能难以解释**：需要人工验证

## 关键要点

- LDA是无监督模型，**自动发现主题**
- 输入是**词频矩阵**（不是TF-IDF）
- 输出是文档-主题分布 + 主题-词分布
- 主题质量用**困惑度**（低好）+ **一致性得分**（高好）评估
- 主题数K需要根据困惑度曲线和业务理解选择


---

## 💡 学习自测

1. 说出「主题模型LDA」的核心定义和适用场景。
2. 用一段代码或伪代码描述其基本流程。
3. 该方法在工程中有哪些常见踩坑点？如何规避？

## 📚 拓展阅读

- 经典教材《数据挖掘：概念与技术》（Jiawei Han）相关章节
- sklearn / 相应 Python 库官方文档
