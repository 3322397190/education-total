# 数据泄漏、Pipeline与ColumnTransformer

> **📌 学习目标**：掌握 数据泄漏、Pipeline与ColumnTransformer 的核心概念、原理与应用
> **🎯 难度等级**：⭐⭐ 中等
> **⏱ 预计时间**：25 分钟
> **🔗 前置知识**：数据挖掘基础知识

**一、数据泄漏的概念**

数据泄漏（Data Leakage）是在模型训练过程中，无意中使用了训练数据中不应该使用的信息，使模型评估结果过于乐观。

**二、数据泄漏的常见形式**

| 类型 | 描述 | 示例 |
|------|------|------|
| 信息泄漏 | 训练时使用了测试数据的信息 | 全局标准化时使用了所有数据的均值和标准差 |
| 时间泄漏 | 用未来的信息预测过去 | 用下个月的销售额预测本月 |
| 特征泄漏 | 特征中包含目标变量的信息 | 用“是否治愈”预测“治疗效果” |

**三、预防数据泄漏的方法**

1. **正确的数据划分**：标准化/归一化在划分后拟合（fit on train only）
2. **Pipeline的使用**：封装预处理和建模步骤，确保顺序正确
3. **时间序列数据**：使用时间顺序划分，不随机划分
4. **特征审查**：移除包含未来信息的特征

**四、Pipeline**

Pipeline将多个数据处理步骤串联起来：

```python
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression

pipeline = Pipeline([
    ('scaler', StandardScaler()),       # 标准化
    ('classifier', LogisticRegression()) # 分类器
])

# 在交叉验证中使用Pipeline自动防止数据泄漏
cross_val_score(pipeline, X, y, cv=5)
```

**五、ColumnTransformer**

当数据包含多种类型属性时，ColumnTransformer可对不同列应用不同处理：

```python
from sklearn.compose import ColumnTransformer
from sklearn.preprocessing import OneHotEncoder

preprocessor = ColumnTransformer([
    ('num', StandardScaler(), numerical_cols),   # 数值列标准化
    ('cat', OneHotEncoder(), categorical_cols)   # 类别列独热编码
])

pipeline = Pipeline([
    ('preprocessor', preprocessor),
    ('classifier', LogisticRegression())
])
```

---

## 💡 学习自测

1. 数据泄漏、Pipeline与ColumnTransformer 的核心思想是什么？
2. 该方法与其他相关技术相比有哪些优势和局限？
3. 在实际项目中应如何应用？

## 📚 拓展阅读

- 《数据挖掘：概念与技术》（Jiawei Han）相关章节
- 相关 Python 库官方文档与开源项目
