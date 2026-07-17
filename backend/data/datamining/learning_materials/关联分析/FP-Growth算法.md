# FP-Growth算法

> **📌 学习目标**：掌握 FP 树构建与递归挖掘过程
> **🎯 难度等级**：⭐⭐ 中等
> **⏱ 预计时间**：25 分钟
> **🔗 前置知识**：数据挖掘基础知识

**一、FP-Growth算法框架**

```python
def fpgrowth(tree, prefix):
    if not tree.has_branch():
        return
    
    for item in tree.header_table:
        # 1. 将item加入前缀
        new_prefix = prefix + [item]
        # 2. 输出频繁项集new_prefix
        print(new_prefix)
        # 3. 构造条件模式基
        cond_patterns = tree.get_conditional_patterns(item)
        # 4. 构造条件FP树
        cond_tree = FP_Tree(cond_patterns, minsup)
        # 5. 递归挖掘
        if cond_tree.header_table:
            fpgrowth(cond_tree, new_prefix)
```

**二、挖掘过程示例**

minsup=2，继续之前的FP树示例：

**挖掘d：**
1. 条件模式基：{a,b}:1, {a,c}:1, {b,c}:1
2. 各项计数：a:2, b:2, c:2（都≥2）
3. 条件FP树包含a,b,c
4. 递归挖掘得到：{a,d}:2, {b,d}:2, {c,d}:2, {a,b,d}:2, {a,c,d}:2, {b,c,d}:2

**三、FP-Growth的优缺点**

| 优点 | 缺点 |
|------|------|
| 无需候选生成 | 构建FP树开销大 |
| 扫描数据库次数少 | 内存消耗可能大 |
| 通常比Apriori快 | 不适合极度稀疏数据 |
| 适用于密集数据 | 实现比Apriori复杂 |

---

## 💡 学习自测

1. FP-Growth算法 的核心思想是什么？
2. 在实际数据挖掘项目中如何应用 FP-Growth算法？
3. 该方法/概念有哪些局限性？如何规避？

## 📚 拓展阅读

- 《数据挖掘：概念与技术》（Jiawei Han）相关章节
- scikit-learn / Python 数据科学生态系统官方文档
