# 读取CSV、Excel与JSON

> **📌 学习目标**：掌握 读取CSV、Excel与JSON 的核心概念、原理与应用
> **🎯 难度等级**：⭐⭐ 中等
> **⏱ 预计时间**：25 分钟
> **🔗 前置知识**：数据挖掘基础知识

**一、读取CSV文件**

CSV（Comma-Separated Values）是最常用的数据存储格式之一：

```python
# 基本读取
df = pd.read_csv('data.csv')

# 常用参数
df = pd.read_csv('data.csv',
                 encoding='utf-8',      # 编码
                 sep=',',               # 分隔符
                 header=0,              # 表头所在行
                 index_col=0,           # 索引列
                 na_values=['NA', ''])  # 缺失值标识
```

**二、读取Excel文件**

```python
# 读取Excel文件
df = pd.read_excel('data.xlsx')

# 指定工作表
df = pd.read_excel('data.xlsx', sheet_name='Sheet1')
```

**三、读取JSON文件**

```python
# 从文件读取JSON
df = pd.read_json('data.json')

# 从API响应读取
import requests
response = requests.get('https://api.example.com/data')
df = pd.read_json(response.text)
```

**四、写入文件**

```python
# 写入CSV
df.to_csv('output.csv', index=False)

# 写入Excel
df.to_excel('output.xlsx', index=False)

# 写入JSON
df.to_json('output.json', orient='records')
```

---

## 💡 学习自测

1. 读取CSV、Excel与JSON 的核心思想是什么？
2. 该方法与其他相关技术相比有哪些优势和局限？
3. 在实际项目中应如何应用？

## 📚 拓展阅读

- 《数据挖掘：概念与技术》（Jiawei Han）相关章节
- 相关 Python 库官方文档与开源项目
