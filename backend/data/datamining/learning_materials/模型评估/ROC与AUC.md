# ROC与AUC

> **📌 学习目标**：掌握 ROC 曲线绘制与 AUC 解释
> **🎯 难度等级**：⭐⭐ 中等
> **⏱ 预计时间**：25 分钟
> **🔗 前置知识**：数据挖掘基础知识

**一、特异度（Specificity）**

$$\text{Specificity} = \frac{TN}{TN + FP}$$

**解读：** 实际为负类的样本中，被正确预测为负类的比例。

**含义：** “负类样本被正确识别的比例”

**与Recall的关系：**
- Recall = 正类的识别率（TP率）
- Specificity = 负类的识别率（TN率）

**二、ROC曲线**

ROC曲线（Receiver Operating Characteristic）是评估二分类器的标准工具：

- **横轴（FPR）** ：假正率 = FP / (FP + TN) = 1 - Specificity
- **纵轴（TPR）** ：真正率 = TP / (TP + FN) = Recall

**绘制方法：**
1. 改变分类阈值
2. 对每个阈值计算（FPR, TPR）
3. 连接这些点形成曲线

**三、AUC（Area Under Curve）**

AUC是ROC曲线下的面积：

| AUC值 | 含义 |
|-------|------|
| 1.0 | 完美分类器 |
| 0.9-1.0 | 优秀 |
| 0.8-0.9 | 良好 |
| 0.7-0.8 | 可用 |
| 0.6-0.7 | 较差 |
| 0.5 | 随机猜测 |

**四、ROC与AUC的优势**

| 优势 | 说明 |
|------|------|
| 阈值无关 | 综合评估所有阈值下的性能 |
| 类别不平衡不敏感 | 不依赖于类别分布 |
| 可比性强 | 可跨模型比较 |

```python
from sklearn.metrics import roc_auc_score, roc_curve

fpr, tpr, thresholds = roc_curve(y_test, y_prob)
auc = roc_auc_score(y_test, y_prob)
```

---

## 💡 学习自测

1. ROC与AUC 的核心思想是什么？
2. 在实际数据挖掘项目中如何应用 ROC与AUC？
3. 该方法/概念有哪些局限性？如何规避？

## 📚 拓展阅读

- 《数据挖掘：概念与技术》（Jiawei Han）相关章节
- scikit-learn / Python 数据科学生态系统官方文档
