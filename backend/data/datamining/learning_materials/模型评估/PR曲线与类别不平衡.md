# PR曲线与类别不平衡

> **📌 学习目标**：掌握 PR曲线与类别不平衡 的核心概念、原理与应用
> **🎯 难度等级**：⭐⭐ 中等
> **⏱ 预计时间**：25 分钟
> **🔗 前置知识**：数据挖掘基础知识

**一、PR曲线的定义**

PR曲线（Precision-Recall Curve）展示了不同阈值下精确率和召回率的权衡：

- **横轴**：召回率（Recall）
- **纵轴**：精确率（Precision）

**二、PR曲线 vs ROC曲线**

| 对比维度 | ROC曲线 | PR曲线 |
|----------|---------|--------|
| 对类别不平衡敏感度 | 不敏感 | 敏感 |
| 正类比例变化时 | AUC变化小 | AUC变化大 |
| 适用场景 | 类别较均衡 | 类别严重不平衡 |
| 关注重点 | 综合性能 | 正类性能 |

**三、何时使用PR曲线？**

**强烈推荐使用PR曲线的场景：**
- 正类样本极少（如1%以下）
- 关注正类的性能（如疾病检测、欺诈检测）
- 类别不平衡且需要优化召回率

**四、PR曲线的解读**

```
高精确率、高召回率 → 曲线靠近右上角（理想状态）
低精确率、低召回率 → 曲线靠近左下角（差劲）
随机猜测 → 水平线（精确率 = 正类比例）
```

**面积评估：**
- PR-AUC越大越好
- 比ROC-AUC对不平衡更敏感

```python
from sklearn.metrics import precision_recall_curve, average_precision_score

precision, recall, thresholds = precision_recall_curve(y_test, y_prob)
ap_score = average_precision_score(y_test, y_prob)
```

---

## 💡 学习自测

1. PR曲线与类别不平衡 的核心思想是什么？
2. 该方法与其他相关技术相比有哪些优势和局限？
3. 在实际项目中应如何应用？

## 📚 拓展阅读

- 《数据挖掘：概念与技术》（Jiawei Han）相关章节
- 相关 Python 库官方文档与开源项目
