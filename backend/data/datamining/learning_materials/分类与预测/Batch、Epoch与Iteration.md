# Batch、Epoch与Iteration

> **📌 学习目标**：掌握 Batch、Epoch与Iteration 的核心概念、原理与应用
> **🎯 难度等级**：⭐⭐ 中等
> **⏱ 预计时间**：25 分钟
> **🔗 前置知识**：数据挖掘基础知识

**一、基本概念**

| 术语 | 定义 |
|------|------|
| Batch（批） | 一次更新所用的样本数 |
| Epoch（轮） | 完整遍历一次训练集 |
| Iteration（迭代） | 一个batch的更新步骤 |

**二、批量训练方法对比**

| 方法 | Batch Size | 更新频率 | 梯度质量 |
|------|------------|----------|----------|
| BGD（批量梯度下降） | n（全部数据） | 每epoch更新一次 | 准确但慢 |
| SGD（随机梯度下降） | 1 | 每个样本更新 | 噪声大 |
| Mini-batch GD | k（如32/64/128） | 每batch更新 | 折中 |

**三、Batch Size的选择**

| Batch Size | 优点 | 缺点 |
|------------|------|------|
| 大（如256+） | 梯度稳定，收敛平稳 | 内存需求大，更新慢 |
| 小（如16-64） | 更新快，易逃离局部最优 | 梯度噪声大 |
| 常用值 | 32, 64, 128 | 根据GPU内存调整 |

**四、训练循环示例**

```python
n_epochs = 100
batch_size = 64
n_batches = len(X_train) // batch_size

for epoch in range(n_epochs):
    # 打乱数据
    indices = np.random.permutation(len(X_train))
    X_shuffled = X_train[indices]
    y_shuffled = y_train[indices]
    
    for i in range(n_batches):
        # 获取一个batch
        X_batch = X_shuffled[i*batch_size:(i+1)*batch_size]
        y_batch = y_shuffled[i*batch_size:(i+1)*batch_size]
        
        # 前向传播、计算损失、反向传播、更新参数
        loss = train_step(X_batch, y_batch)
    
    print(f"Epoch {epoch+1}: loss={loss:.4f}")
```

---

## 💡 学习自测

1. Batch、Epoch与Iteration 的核心思想是什么？
2. 该方法与其他相关技术相比有哪些优势和局限？
3. 在实际项目中应如何应用？

## 📚 拓展阅读

- 《数据挖掘：概念与技术》（Jiawei Han）相关章节
- 相关 Python 库官方文档与开源项目
