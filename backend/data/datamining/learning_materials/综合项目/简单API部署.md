# 简单API部署

> **📌 学习目标**：掌握 简单API部署 的核心概念、原理与应用
> **🎯 难度等级**：⭐⭐ 中等
> **⏱ 预计时间**：25 分钟
> **🔗 前置知识**：数据挖掘基础知识

**一、使用Flask部署模型**

```python
from flask import Flask, request, jsonify
import joblib
import numpy as np

app = Flask(__name__)
model = joblib.load('model.joblib')

@app.route('/predict', methods=['POST'])
def predict():
    data = request.json
    features = np.array(data['features']).reshape(1, -1)
    prediction = model.predict(features)
    probability = model.predict_proba(features)
    
    return jsonify({
        'prediction': int(prediction[0]),
        'probability': probability.tolist()
    })

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
```

**二、使用FastAPI（更现代）**

```python
from fastapi import FastAPI
from pydantic import BaseModel
import joblib
import numpy as np

app = FastAPI()
model = joblib.load('model.joblib')

class InputData(BaseModel):
    features: list

@app.post("/predict")
def predict(data: InputData):
    features = np.array(data.features).reshape(1, -1)
    prediction = model.predict(features)
    probability = model.predict_proba(features)
    return {
        "prediction": int(prediction[0]),
        "probability": probability.tolist()
    }
```

**三、部署选项**

| 方式 | 适用场景 |
|------|----------|
| Flask/FastAPI | 小规模、原型 |
| Docker | 容器化部署 |
| 云服务（AWS SageMaker等） | 生产级部署 |
| 边缘设备 | ONNX/TensorRT |

---

## 💡 学习自测

1. 简单API部署 的核心思想是什么？
2. 该方法与其他相关技术相比有哪些优势和局限？
3. 在实际项目中应如何应用？

## 📚 拓展阅读

- 《数据挖掘：概念与技术》（Jiawei Han）相关章节
- 相关 Python 库官方文档与开源项目
