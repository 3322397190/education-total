# Lift、Leverage与Conviction

> **📌 学习目标**：掌握 Lift、Leverage与Conviction 的核心概念、原理与应用
> **🎯 难度等级**：⭐⭐ 中等
> **⏱ 预计时间**：25 分钟
> **🔗 前置知识**：数据挖掘基础知识

**一、提升度（Lift）**

$$\text{Lift}(X \rightarrow Y) = \frac{s(X \cup Y)}{s(X) \times s(Y)} = \frac{c(X \rightarrow Y)}{s(Y)}$$

| Lift值 | 含义 |
|--------|------|
| >1 | X和Y正相关，规则有趣 |
| =1 | 独立，规则无意义 |
| <1 | 负相关，规则有误 |

**示例：** 茶→咖啡

| | 咖啡 | 非咖啡 |
|---|---|---|
| 茶 | 15% | 5% |
| 非茶 | 65% | 15% |

s(茶→咖啡)=15%，s(茶)=20%，s(咖啡)=80%
Lift = 0.15/(0.20×0.80)=0.9375 < 1 → 负相关

虽然置信度75%很高，但实际上喝茶降低了喝咖啡的概率（80%→75%）。

**二、Leverage**

Leverage是支持度的偏差：

$$\text{Leverage}(X \rightarrow Y) = s(X \cup Y) - s(X) \times s(Y)$$

- 正值：正相关
- 负值：负相关
- 越大越有趣

**三、Conviction**

$$\text{Conviction}(X \rightarrow Y) = \frac{1 - s(Y)}{1 - c(X \rightarrow Y)}$$

- Conviction→1：独立
- Conviction→∞：强关联

---

## 💡 学习自测

1. Lift、Leverage与Conviction 的核心思想是什么？
2. 该方法与其他相关技术相比有哪些优势和局限？
3. 在实际项目中应如何应用？

## 📚 拓展阅读

- 《数据挖掘：概念与技术》（Jiawei Han）相关章节
- 相关 Python 库官方文档与开源项目
