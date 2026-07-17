# PyTorch MLP分类实验

> **📌 学习目标**：掌握 PyTorch MLP分类实验 的核心概念、原理与应用
> **🎯 难度等级**：⭐⭐ 中等
> **⏱ 预计时间**：25 分钟
> **🔗 前置知识**：数据挖掘基础知识

**一、PyTorch基础**

PyTorch是目前最流行的深度学习框架之一：

**核心组件：**
- `torch.Tensor`：多维数组（GPU加速）
- `torch.nn.Module`：构建神经网络的基础类
- `torch.optim`：优化器（Adam, SGD等）
- `torch.utils.data.DataLoader`：数据加载器

**二、MLP分类器代码示例**

```python
import torch
import torch.nn as nn
import torch.optim as optim
from torch.utils.data import DataLoader, TensorDataset

# 1. 定义模型
class MLPClassifier(nn.Module):
    def __init__(self, input_dim, hidden_dim, output_dim):
        super().__init__()
        self.fc1 = nn.Linear(input_dim, hidden_dim)
        self.fc2 = nn.Linear(hidden_dim, hidden_dim)
        self.fc3 = nn.Linear(hidden_dim, output_dim)
        self.relu = nn.ReLU()
        self.dropout = nn.Dropout(0.3)
    
    def forward(self, x):
        x = self.relu(self.fc1(x))
        x = self.dropout(x)
        x = self.relu(self.fc2(x))
        x = self.dropout(x)
        x = self.fc3(x)
        return x

# 2. 准备数据
dataset = TensorDataset(X_train_tensor, y_train_tensor)
dataloader = DataLoader(dataset, batch_size=64, shuffle=True)

# 3. 初始化
model = MLPClassifier(784, 256, 10)
criterion = nn.CrossEntropyLoss()
optimizer = optim.Adam(model.parameters(), lr=0.001)

# 4. 训练循环
for epoch in range(50):
    for X_batch, y_batch in dataloader:
        optimizer.zero_grad()
        outputs = model(X_batch)
        loss = criterion(outputs, y_batch)
        loss.backward()
        optimizer.step()
    print(f"Epoch {epoch+1}: loss={loss.item():.4f}")

# 5. 评估
model.eval()
with torch.no_grad():
    y_pred = model(X_test_tensor)
    accuracy = (y_pred.argmax(dim=1) == y_test_tensor).float().mean()
    print(f"Test accuracy: {accuracy:.4f}")
```

**三、实验流程建议**

| 步骤 | 内容 |
|------|------|
| 1 | 数据准备（加载、划分、标准化） |
| 2 | 定义模型（确定层数和神经元数） |
| 3 | 选择损失函数和优化器 |
| 4 | 训练模型（监控验证损失） |
| 5 | 调参（学习率、批次大小、层数） |
| 6 | 最终评估（测试集） |

---

## 💡 学习自测

1. PyTorch MLP分类实验 的核心思想是什么？
2. 该方法与其他相关技术相比有哪些优势和局限？
3. 在实际项目中应如何应用？

## 📚 拓展阅读

- 《数据挖掘：概念与技术》（Jiawei Han）相关章节
- 相关 Python 库官方文档与开源项目
