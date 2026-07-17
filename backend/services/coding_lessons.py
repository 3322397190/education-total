"""
分步骤编程课程数据 (Coding Lessons)

数据结构：每个 lesson = 一道完整的编程实训，
内部拆分为若干 step；每个 step 包含：
- 教学讲解、初始代码、参考答案、3 级提示、常见错误、自动评测规则

目前已实现课程：
- decision_tree_iris  使用决策树完成鸢尾花分类（完整示范）
- k_nearest_iris      使用 K 近邻完成鸢尾花分类
- linear_regression_housing    使用线性回归预测房价（diabetes 数据集）
- random_forest_wine  使用随机森林完成葡萄酒分类
- dbscan_demo         使用 DBSCAN 聚类
- correlation_analysis 探索性数据分析：相关性分析
- titanic_logistic    泰坦尼克号生存预测（逻辑回归）
"""
from __future__ import annotations
import ast
from typing import Dict, List, Any
from services.coding_sandbox import validate_code
from services.coding_module_lessons import MODULE_LESSONS, MODULE_META


# ===========================================================================
# 公共片段
# ===========================================================================

IRIS_DESCRIPTION = (
    "本课程使用经典的「鸢尾花（Iris）」数据集，通过 scikit-learn 训练一个决策树模型，"
    "把鸢尾花按照特征自动分为 3 个品种。"
    "我们将一步步带你完成：加载数据 → 查看数据 → 划分训练/测试集 → 创建模型 → 训练 → 预测 → 评估 → 可视化。"
)
IRIS_DATASET = {
    "id": "iris",
    "name": "鸢尾花 (Iris)",
    "filename": "iris.csv",
    "description": "150 条样本，4 个特征（花萼长宽、花瓣长宽），目标列为 species（setosa/versicolor/virginica 3 个品种）。",
    "columns": [
        {"name": "sepal_length", "type": "数值", "description": "花萼长度（cm）"},
        {"name": "sepal_width",  "type": "数值", "description": "花萼宽度（cm）"},
        {"name": "petal_length", "type": "数值", "description": "花瓣长度（cm）"},
        {"name": "petal_width",  "type": "数值", "description": "花瓣宽度（cm）"},
        {"name": "species",      "type": "标签", "description": "鸢尾花品种"},
    ],
    "shape": [150, 5],
    "preview": [
        ["sepal_length", "sepal_width", "petal_length", "petal_width", "species"],
        [5.1, 3.5, 1.4, 0.2, "setosa"],
        [4.9, 3.0, 1.4, 0.2, "setosa"],
        [4.7, 3.2, 1.3, 0.2, "setosa"],
        [7.0, 3.2, 4.7, 1.4, "versicolor"],
        [6.4, 3.2, 4.5, 1.5, "versicolor"],
    ],
}

WINE_DESCRIPTION = (
    "本课程使用 sklearn 自带的葡萄酒（Wine）数据集（项目内置 wine.csv），训练一个随机森林分类器区分 3 种葡萄酒。"
)
WINE_DATASET = {
    "id": "wine",
    "name": "葡萄酒 (Wine)",
    "filename": "wine.csv",
    "description": "178 条样本，13 个化学特征，标签 target 表示 3 种葡萄酒的类别（0/1/2）。",
    "columns": [
        {"name": "alcohol", "type": "数值"}, {"name": "malic_acid", "type": "数值"},
        {"name": "ash", "type": "数值"}, {"name": "alcalinity", "type": "数值"},
        {"name": "magnesium", "type": "数值"}, {"name": "total_phenols", "type": "数值"},
        {"name": "flavanoids", "type": "数值"}, {"name": "nonflavanoid_phenols", "type": "数值"},
        {"name": "proanthocyanins", "type": "数值"}, {"name": "color_intensity", "type": "数值"},
        {"name": "hue", "type": "数值"}, {"name": "od_ratio", "type": "数值"},
        {"name": "proline", "type": "数值"},
        {"name": "target", "type": "标签"},
    ],
    "shape": [178, 14],
    "preview": [
        ["alcohol", "malic_acid", "ash", "alcalinity", "target"],
        [14.23, 2.43, 2.43, 17.0, 0],
        [13.2, 2.14, 2.65, 19.0, 0],
        [13.16, 2.36, 2.67, 18.6, 0],
    ],
}

DIABETES_DESCRIPTION = (
    "本课程使用 sklearn 自带的糖尿病（Diabetes）回归数据集，训练一个线性回归模型，"
    "根据患者基线特征预测 1 年后疾病进展的量化指标。"
)
DIABETES_DATASET = {
    "id": "diabetes",
    "name": "糖尿病 (Diabetes)",
    "filename": "diabetes.csv",
    "description": "442 条样本，10 个基线特征（年龄、性别、BMI、血压等），标签 target 为 1 年后疾病进展的量化指标。",
    "columns": [
        {"name": "age", "type": "数值"}, {"name": "sex", "type": "数值"},
        {"name": "bmi", "type": "数值"}, {"name": "bp", "type": "数值"},
        {"name": "s1", "type": "数值"}, {"name": "s2", "type": "数值"},
        {"name": "s3", "type": "数值"}, {"name": "s4", "type": "数值"},
        {"name": "s5", "type": "数值"}, {"name": "s6", "type": "数值"},
        {"name": "target", "type": "标签"},
    ],
    "shape": [442, 11],
    "preview": [
        ["age", "sex", "bmi", "bp", "target"],
        [0.038, 0.051, 0.062, 0.022, 151.0],
        [-0.002, -0.044, -0.043, -0.036, 75.0],
    ],
}

TITANIC_DESCRIPTION = (
    "本课程使用泰坦尼克号乘客数据（项目内置 titanic.csv），训练一个简单的逻辑回归模型，"
    "预测乘客是否生还。"
)
TITANIC_DATASET = {
    "id": "titanic",
    "name": "泰坦尼克号 (Titanic)",
    "filename": "titanic.csv",
    "description": "精简后约 200 条样本，包含 Pclass、Sex、Age、Fare 等特征，survived 为标签（0/1）。",
    "columns": [
        {"name": "Pclass", "type": "类别"}, {"name": "Sex", "type": "类别"},
        {"name": "Age", "type": "数值"}, {"name": "Fare", "type": "数值"},
        {"name": "survived", "type": "标签"},
    ],
    "shape": [200, 5],
    "preview": [
        ["Pclass", "Sex", "Age", "Fare", "survived"],
        [3, "male", 22.0, 7.25, 0],
        [1, "female", 38.0, 71.28, 1],
        [3, "female", 26.0, 7.92, 1],
    ],
}


# ===========================================================================
# 1. 使用决策树完成鸢尾花分类（完整示范课程）
# ===========================================================================

DECISION_TREE_IRIS = {
    "id": "decision_tree_iris",
    "title": "使用决策树完成鸢尾花分类",
    "description": IRIS_DESCRIPTION,
    "difficulty": "beginner",
    "category": "分类算法",
    "estimatedMinutes": 45,
    "tags": ["决策树", "分类", "sklearn", "鸢尾花"],
    "prerequisites": ["python_basic", "pandas_basic"],
    "objectives": [
        "掌握 pandas 读取 CSV 数据",
        "理解特征 X 与标签 y 的划分",
        "使用 sklearn 拆分训练集和测试集",
        "创建并训练决策树模型",
        "完成模型评估和可视化",
    ],
    "dataset": IRIS_DATASET,
    "relatedExercises": [
        {"id": "k_nearest_iris", "title": "使用 K 近邻完成鸢尾花分类", "relation": "同类算法"},
        {"id": "random_forest_wine", "title": "使用随机森林完成葡萄酒分类", "relation": "进阶：同家族算法"},
        {"id": "titanic_logistic", "title": "使用逻辑回归预测泰坦尼克号生还", "relation": "变式：二分类"},
    ],
    "steps": [
        # ---- Step 1: 导入工具库 ----
        {
            "id": "step-1",
            "title": "导入数据分析和机器学习工具库",
            "objective": "学会使用 import 导入 pandas、numpy、matplotlib 和 sklearn。",
            "why": "数据挖掘工作离不开数据处理、计算和建模工具，这些库是 Python 数据科学的事实标准。",
            "explanation": (
                "**pandas** 是最常用的表格数据处理库，可以读取 CSV、Excel、SQL 等多种数据源；\n"
                "**numpy** 提供高性能的数值计算能力（数组、矩阵运算）；\n"
                "**matplotlib** 用于绘制折线图、柱状图、散点图等；\n"
                "**sklearn**（scikit-learn）集成了几乎所有主流的机器学习算法。\n\n"
                "我们习惯将常用库用别名简化：\n"
                "- `import pandas as pd`\n"
                "- `import numpy as np`\n"
                "- `import matplotlib.pyplot as plt`\n"
                "别名不是必须，但能少打很多字，并和社区惯例保持一致。"
            ),
            "knowledgePoints": ["import 语句", "as 别名", "常用数据科学库"],
            "functionDocs": [
                {"name": "import", "signature": "import <module> [as <alias>]", "description": "导入一个 Python 模块，可选别名。"},
            ],
            "task": "请依次导入 pandas（别名 pd）、numpy（别名 np）。",
            "starterCode": "# 第 1 步：导入工具库\n# 请在下方依次导入 pandas (别名 pd) 和 numpy (别名 np)\n",
            "referenceAnswer": (
                "import pandas as pd\n"
                "import numpy as np"
            ),
            "hints": [
                {"level": 1, "content": "Python 中导入模块使用 import 关键字，例如 import math。"},
                {"level": 2, "content": "使用 as 给模块起别名，例如 import pandas as pd。"},
                {"level": 3, "content": "请同时导入：import pandas as pd 和 import numpy as np"},
            ],
            "commonErrors": [
                {"pattern": r"^import\s+panda\b", "errorType": "拼写错误",
                 "explanation": "你输入的是 panda，但正确的库名称是 pandas，末尾需要加字母 s。",
                 "suggestion": "修正为：import pandas as pd"},
                {"pattern": r"^import\s+pandas\s*$", "errorType": "缺少别名",
                 "explanation": "你已经成功导入 pandas，但本题要求将它简写为 pd。",
                 "suggestion": "补充 as pd：import pandas as pd"},
                {"pattern": r"from\s+pandas", "errorType": "不必要的写法",
                 "explanation": "本题使用简单的 import 即可，不必用 from ... import ...",
                 "suggestion": "改用：import pandas as pd"},
            ],
            "evaluator": {
                "requiredImports": ["pandas", "numpy"],
                "requiredAliases": {"pandas": "pd", "numpy": "np"},
            },
            "expectedOutput": {"type": "silent"},
            "score": 8,
        },
        # ---- Step 2: 加载数据 ----
        {
            "id": "step-2",
            "title": "加载数据集",
            "objective": "使用 pandas 读取 iris.csv 并存为 data 变量。",
            "why": "数据是建模的基础。pandas 的 read_csv 可以把 CSV 文件读为 DataFrame（类似 Excel 表）。",
            "explanation": (
                "`pd.read_csv(\"iris.csv\")` 会把当前目录下的 `iris.csv` 读取为 DataFrame。\n"
                "我们通常把读到的数据赋给一个变量，例如 `data`，方便后面反复使用。\n"
                "DataFrame 是 pandas 的核心数据结构，可以理解为「带行列标签的二维表」。"
            ),
            "knowledgePoints": ["pd.read_csv", "DataFrame", "变量赋值"],
            "functionDocs": [
                {"name": "pd.read_csv", "signature": "pd.read_csv(filepath_or_buffer)", "description": "读取 CSV 文件为 DataFrame。"},
            ],
            "task": "使用 pd.read_csv() 读取 iris.csv，并把结果保存到 data 变量中。",
            "starterCode": (
                "import pandas as pd\n"
                "import numpy as np\n"
                "\n"
                "# 第 2 步：读取 iris.csv 到 data\n"
                "data = \n"
            ),
            "referenceAnswer": (
                "import pandas as pd\n"
                "import numpy as np\n"
                "\n"
                "data = pd.read_csv(\"iris.csv\")"
            ),
            "hints": [
                {"level": 1, "content": "pandas 提供了 read_csv 函数读取 CSV 文件。"},
                {"level": 2, "content": "可以使用 pd.read_csv(\"iris.csv\")。"},
                {"level": 3, "content": "data = pd.read_csv(\"iris.csv\")"},
            ],
            "commonErrors": [
                {"pattern": r"read_csv\(\s*['\"]iris\.txt", "errorType": "文件名错误",
                 "explanation": "未找到 iris.txt，请检查文件名。",
                 "suggestion": "使用 pd.read_csv(\"iris.csv\")"},
                {"pattern": r"pd\.read_csv\s*\(\s*\)", "errorType": "缺少参数",
                 "explanation": "read_csv 必须传入文件路径。",
                 "suggestion": "使用 pd.read_csv(\"iris.csv\")"},
                {"pattern": r"data\s*=", "errorType": "赋值变量错误",
                 "explanation": "题目要求将数据保存到 data 变量。",
                 "suggestion": "data = pd.read_csv(\"iris.csv\")"},
            ],
            "evaluator": {
                "requiredImports": ["pandas"],
                "requiredVariables": ["data"],
                "variableTypes": {"data": "DataFrame"},
            },
            "expectedOutput": {"type": "dataframe", "previewShape": [150, 5]},
            "score": 10,
        },
        # ---- Step 3: 查看数据 ----
        {
            "id": "step-3",
            "title": "查看数据集前 5 行",
            "objective": "使用 head() 查看数据集前 5 行。",
            "why": "拿到数据后第一件事就是「打开看看」，了解字段名称、值类型、有没有缺失。",
            "explanation": (
                "`DataFrame.head()` 默认显示前 5 行。\n"
                "- `head()`  = 前 5 行\n"
                "- `head(10)` = 前 10 行\n"
                "- `tail()`  = 后 5 行\n"
                "这一步会返回一个表格预览，前端会用表格形式展示。"
            ),
            "knowledgePoints": ["DataFrame.head"],
            "functionDocs": [
                {"name": "DataFrame.head", "signature": "DataFrame.head(n=5)", "description": "返回前 n 行数据。"},
            ],
            "task": "调用 data.head() 查看数据集前 5 行。",
            "starterCode": (
                "import pandas as pd\n"
                "import numpy as np\n"
                "\n"
                "data = pd.read_csv(\"iris.csv\")\n"
                "\n"
                "# 第 3 步：查看前 5 行\n"
            ),
            "referenceAnswer": "data.head()",
            "hints": [
                {"level": 1, "content": "DataFrame 自带 head 方法可以查看前几行。"},
                {"level": 2, "content": "调用 data.head() 即可。"},
                {"level": 3, "content": "data.head()"},
            ],
            "commonErrors": [
                {"pattern": r"data\.head\((?!5\))", "errorType": "参数不当",
                 "explanation": "head() 默认查看前 5 行，本题保持默认即可。",
                 "suggestion": "data.head()"},
                {"pattern": r"print\(data\.head", "errorType": "多余包装",
                 "explanation": "在交互式或 notebook 环境下，直接写 data.head() 即可看到表格。",
                 "suggestion": "data.head()"},
            ],
            "evaluator": {
                "requiredCalls": ["data.head"],
            },
            "expectedOutput": {"type": "dataframe", "previewShape": [5, 5]},
            "score": 8,
        },
        # ---- Step 4: 查看数据形状 ----
        {
            "id": "step-4a",
            "title": "查看数据行列数（shape）",
            "objective": "了解数据集有多少行、多少列。",
            "why": "shape 是数据分析第一步：通过 (行数, 列数) 直观判断数据规模。",
            "explanation": "DataFrame.shape 返回一个元组 (行数, 列数)。例如 (150, 5) 表示 150 行 5 列。",
            "knowledgePoints": ["DataFrame.shape"],
            "functionDocs": [
                {"name": "DataFrame.shape", "signature": "DataFrame.shape", "description": "返回 (行数, 列数) 元组。"},
            ],
            "task": "查看 data 的形状。",
            "starterCode": (
                "import pandas as pd\n"
                "import numpy as np\n"
                "\n"
                "data = pd.read_csv(\"iris.csv\")\n"
                "\n"
                "# 第 4 步 (a)：查看数据形状\n"
            ),
            "referenceAnswer": "data.shape",
            "hints": [
                {"level": 1, "content": "DataFrame 有 shape 属性。"},
                {"level": 2, "content": "直接写 data.shape 即可，不需要加括号。"},
                {"level": 3, "content": "data.shape"},
            ],
            "commonErrors": [
                {"pattern": r"data\.shape\(\)", "errorType": "误用括号",
                 "explanation": "shape 是属性而不是方法，不要加括号。",
                 "suggestion": "data.shape"},
            ],
            "evaluator": {"requiredCalls": ["data.shape"]},
            "expectedOutput": {"type": "silent"},
            "score": 6,
        },
        {
            "id": "step-4b",
            "title": "查看字段名称和类型",
            "objective": "查看每一列的字段名、数据类型和缺失值情况。",
            "why": "info() 一次性给出列名、非空数量和数据类型，是数据质量检查的利器。",
            "explanation": "DataFrame.info() 打印：列名、非空数、dtype、内存占用。",
            "knowledgePoints": ["DataFrame.info"],
            "functionDocs": [
                {"name": "DataFrame.info", "signature": "DataFrame.info()", "description": "打印列信息概览。"},
            ],
            "task": "查看 data 的字段概览。",
            "starterCode": (
                "import pandas as pd\n"
                "import numpy as np\n"
                "\n"
                "data = pd.read_csv(\"iris.csv\")\n"
                "\n"
                "# 第 4 步 (b)：查看字段信息\n"
            ),
            "referenceAnswer": "data.info()",
            "hints": [
                {"level": 1, "content": "DataFrame 有 info 方法可以查看整体信息。"},
                {"level": 2, "content": "调用 data.info() 即可。"},
                {"level": 3, "content": "data.info()"},
            ],
            "commonErrors": [
                {"pattern": r"data\.info\s*\(\s*\)", "errorType": "缺少括号",
                 "explanation": "info() 后面需要加括号，因为它是方法。",
                 "suggestion": "data.info()"},
            ],
            "evaluator": {"requiredCalls": ["data.info"]},
            "expectedOutput": {"type": "silent"},
            "score": 6,
        },
        {
            "id": "step-4c",
            "title": "查看数值字段统计信息",
            "objective": "使用 describe() 查看数值字段的均值、标准差、最大最小值等。",
            "why": "describe() 给出 count/mean/std/min/25%/50%/75%/max，帮助快速了解数据分布。",
            "explanation": "DataFrame.describe() 默认对数值列计算常用统计量。",
            "knowledgePoints": ["DataFrame.describe"],
            "functionDocs": [
                {"name": "DataFrame.describe", "signature": "DataFrame.describe()", "description": "数值列统计概览。"},
            ],
            "task": "查看 data 的统计信息。",
            "starterCode": (
                "import pandas as pd\n"
                "import numpy as np\n"
                "\n"
                "data = pd.read_csv(\"iris.csv\")\n"
                "\n"
                "# 第 4 步 (c)：查看统计信息\n"
            ),
            "referenceAnswer": "data.describe()",
            "hints": [
                {"level": 1, "content": "DataFrame 有 describe 方法统计数值列。"},
                {"level": 2, "content": "调用 data.describe()。"},
                {"level": 3, "content": "data.describe()"},
            ],
            "commonErrors": [
                {"pattern": r"data\.describe[^()]", "errorType": "缺少括号",
                 "explanation": "describe 是方法，需要加括号。",
                 "suggestion": "data.describe()"},
            ],
            "evaluator": {"requiredCalls": ["data.describe"]},
            "expectedOutput": {"type": "silent"},
            "score": 6,
        },
        # ---- Step 5: 划分特征和标签 ----
        {
            "id": "step-5",
            "title": "划分特征 X 和标签 y",
            "objective": "把数据分为特征矩阵 X 和标签向量 y。",
            "why": "监督学习需要「自变量 X」和「因变量 y」。我们要让模型从 X 学到预测 y 的规律。",
            "explanation": (
                "本任务：\n"
                "- X = data 去掉 species 列后的剩余列（特征）\n"
                "- y = data 的 species 列（标签）\n\n"
                "使用 `data.drop(\"species\", axis=1)` 删除一列（axis=1 表示按列）。\n"
                "使用 `data[\"species\"]` 选中一列作为 Series。"
            ),
            "knowledgePoints": ["特征与标签", "DataFrame.drop", "axis 参数"],
            "functionDocs": [
                {"name": "DataFrame.drop", "signature": "DataFrame.drop(labels, axis=1)", "description": "删除指定行或列，axis=1 表示按列删除。"},
            ],
            "task": "把 data 拆成 X（特征）和 y（标签 species）。",
            "starterCode": (
                "import pandas as pd\n"
                "import numpy as np\n"
                "\n"
                "data = pd.read_csv(\"iris.csv\")\n"
                "\n"
                "# 第 5 步：划分特征 X 和标签 y\n"
                "X = data.drop(\"____\", axis=____)\n"
                "y = data[\"____\"]\n"
            ),
            "referenceAnswer": (
                "X = data.drop(\"species\", axis=1)\n"
                "y = data[\"species\"]"
            ),
            "hints": [
                {"level": 1, "content": "特征是除 species 以外的所有列，标签就是 species。"},
                {"level": 2, "content": "用 data.drop 删除 species 列，axis 参数决定按列删除。"},
                {"level": 3, "content": "X = data.drop(\"species\", axis=1)\ny = data[\"species\"]"},
            ],
            "commonErrors": [
                {"pattern": r"data\.drop\([^)]*axis\s*=\s*0", "errorType": "axis 错误",
                 "explanation": "axis=0 是按行删除，axis=1 才是按列删除。",
                 "suggestion": "使用 axis=1"},
                {"pattern": r"X\s*=\s*data\b(?!\s*\.\s*drop)", "errorType": "未删除标签列",
                 "explanation": "X 应该只包含特征列，请删除 species。",
                 "suggestion": "X = data.drop(\"species\", axis=1)"},
                {"pattern": r"y\s*=\s*data\.drop", "errorType": "y 应该是 Series",
                 "explanation": "y 应使用 data[\"species\"] 选中单列。",
                 "suggestion": "y = data[\"species\"]"},
            ],
            "evaluator": {
                "requiredVariables": ["X", "y"],
                "variableTypes": {"X": "DataFrame", "y": "Series"},
                "customCheck": "X.shape[1] == 4 and y.name == 'species'",
            },
            "expectedOutput": {"type": "silent"},
            "score": 10,
        },
        # ---- Step 6: 划分训练/测试集 ----
        {
            "id": "step-6",
            "title": "划分训练集和测试集",
            "objective": "使用 train_test_split 把数据按 80/20 划分。",
            "why": "必须留一部分「未见过」的数据来评估模型，否则会高估效果。",
            "explanation": (
                "`train_test_split` 是 sklearn 提供的划分函数。\n"
                "- `test_size=0.2` 表示测试集占 20%\n"
                "- `random_state=42` 固定随机种子，结果可复现\n\n"
                "返回 4 个变量：X_train, X_test, y_train, y_test。"
            ),
            "knowledgePoints": ["训练集/测试集", "train_test_split", "test_size", "random_state"],
            "functionDocs": [
                {"name": "train_test_split", "signature": "train_test_split(X, y, test_size, random_state)",
                 "description": "把 X、y 拆为训练集和测试集。"},
            ],
            "task": "请补全下面的代码：用 train_test_split 按 20% 测试集比例划分。",
            "starterCode": (
                "import pandas as pd\n"
                "import numpy as np\n"
                "from sklearn.model_selection import train_test_split\n"
                "\n"
                "data = pd.read_csv(\"iris.csv\")\n"
                "X = data.drop(\"species\", axis=1)\n"
                "y = data[\"species\"]\n"
                "\n"
                "# 第 6 步：划分训练集和测试集，测试集比例 0.2\n"
                "X_train, X_test, y_train, y_test = train_test_split(\n"
                "    X, y,\n"
                "    test_size=____,\n"
                "    random_state=42\n"
                ")\n"
            ),
            "referenceAnswer": (
                "X_train, X_test, y_train, y_test = train_test_split(\n"
                "    X, y,\n"
                "    test_size=0.2,\n"
                "    random_state=42\n"
                ")"
            ),
            "hints": [
                {"level": 1, "content": "test_size 决定测试集占比，常见值是 0.2 或 0.25。"},
                {"level": 2, "content": "test_size 需要填一个 0~1 之间的小数。"},
                {"level": 3, "content": "test_size=0.2"},
            ],
            "commonErrors": [
                {"pattern": r"test_size\s*=\s*0\.5", "errorType": "测试集过大",
                 "explanation": "0.5 表示一半数据用于测试，浪费训练数据；通常用 0.2。",
                 "suggestion": "使用 test_size=0.2"},
                {"pattern": r"test_size\s*=\s*20", "errorType": "单位错误",
                 "explanation": "test_size 是比例（0~1），不是百分数。",
                 "suggestion": "使用 test_size=0.2"},
                {"pattern": r"test_size\s*=\s*1", "errorType": "没有训练数据",
                 "explanation": "test_size=1 表示全部数据用于测试，没有训练数据。",
                 "suggestion": "使用 test_size=0.2"},
            ],
            "evaluator": {
                "requiredVariables": ["X_train", "X_test", "y_train", "y_test"],
                "requiredKwargValues": [
                    {"call": "train_test_split", "kwargs": {"test_size": 0.2, "random_state": 42}}
                ],
                "customCheck": "len(X_test) == int(len(X) * 0.2) and X_train.shape[1] == X.shape[1]",
            },
            "expectedOutput": {"type": "silent"},
            "score": 10,
        },
        # ---- Step 7: 创建决策树模型 ----
        {
            "id": "step-7",
            "title": "创建决策树模型",
            "objective": "使用 sklearn 创建 DecisionTreeClassifier，并设置 max_depth。",
            "why": "max_depth 控制树的深度，是防止过拟合最重要的参数。",
            "explanation": (
                "决策树通过一系列 if/else 规则把数据分到不同分支，最终完成分类。\n"
                "sklearn 的 `DecisionTreeClassifier` 是实现。\n"
                "常用参数：\n"
                "- `max_depth`：树的最大深度（越大越复杂，越小越简单）\n"
                "- `random_state`：固定随机种子"
            ),
            "knowledgePoints": ["决策树", "DecisionTreeClassifier", "max_depth"],
            "functionDocs": [
                {"name": "DecisionTreeClassifier", "signature": "DecisionTreeClassifier(max_depth=None, random_state=42)",
                 "description": "sklearn 决策树分类器。"},
            ],
            "task": "创建一个名为 model 的决策树分类器，max_depth=3，random_state=42。",
            "starterCode": (
                "import pandas as pd\n"
                "import numpy as np\n"
                "from sklearn.model_selection import train_test_split\n"
                "from sklearn.tree import DecisionTreeClassifier\n"
                "\n"
                "data = pd.read_csv(\"iris.csv\")\n"
                "X = data.drop(\"species\", axis=1)\n"
                "y = data[\"species\"]\n"
                "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\n"
                "\n"
                "# 第 7 步：创建决策树模型，max_depth=3\n"
                "model = DecisionTreeClassifier(\n"
                "    max_depth=____,\n"
                "    random_state=42\n"
                ")\n"
            ),
            "referenceAnswer": (
                "model = DecisionTreeClassifier(\n"
                "    max_depth=3,\n"
                "    random_state=42\n"
                ")"
            ),
            "hints": [
                {"level": 1, "content": "DecisionTreeClassifier 是 sklearn 中的决策树分类器。"},
                {"level": 2, "content": "max_depth 是树的深度参数，建议从 3 开始尝试。"},
                {"level": 3, "content": "max_depth=3"},
            ],
            "commonErrors": [
                {"pattern": r"max_depth\s*=\s*[\"']", "errorType": "类型错误",
                 "explanation": "max_depth 应该是整数，不是字符串。",
                 "suggestion": "使用 max_depth=3"},
                {"pattern": r"max_depth\s*=\s*None", "errorType": "可能过拟合",
                 "explanation": "max_depth=None 表示树会无限增长，容易过拟合。本题请指定 3。",
                 "suggestion": "使用 max_depth=3"},
            ],
            "evaluator": {
                "requiredVariables": ["model"],
                "requiredCalls": ["DecisionTreeClassifier"],
                "requiredKwargValues": [
                    {"call": "DecisionTreeClassifier", "kwargs": {"max_depth": 3, "random_state": 42}}
                ],
                "variableTypes": {"model": "DecisionTreeClassifier"},
                "customCheck": "hasattr(model, 'max_depth') and model.max_depth == 3",
            },
            "expectedOutput": {"type": "silent"},
            "score": 10,
        },
        # ---- Step 8: 训练模型 ----
        {
            "id": "step-8",
            "title": "训练模型",
            "objective": "使用 fit() 让模型从训练集中学习规律。",
            "why": "fit 是「学习」动作：模型看到 X_train 和 y_train 之后，内部参数被调整。",
            "explanation": "调用 `model.fit(X_train, y_train)`，sklearn 会自动完成训练。",
            "knowledgePoints": ["fit", "模型训练"],
            "functionDocs": [
                {"name": "Estimator.fit", "signature": "model.fit(X, y)", "description": "使用训练数据拟合模型。"},
            ],
            "task": "请补全：使用 fit 训练决策树模型。",
            "starterCode": (
                "import pandas as pd\n"
                "import numpy as np\n"
                "from sklearn.model_selection import train_test_split\n"
                "from sklearn.tree import DecisionTreeClassifier\n"
                "\n"
                "data = pd.read_csv(\"iris.csv\")\n"
                "X = data.drop(\"species\", axis=1)\n"
                "y = data[\"species\"]\n"
                "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\n"
                "model = DecisionTreeClassifier(max_depth=3, random_state=42)\n"
                "\n"
                "# 第 8 步：训练模型\n"
                "model.____(____, ____)\n"
            ),
            "referenceAnswer": "model.fit(X_train, y_train)",
            "hints": [
                {"level": 1, "content": "sklearn 中所有模型都通过 fit 方法训练。"},
                {"level": 2, "content": "调用 model.fit，传入训练特征和标签。"},
                {"level": 3, "content": "model.fit(X_train, y_train)"},
            ],
            "commonErrors": [
                {"pattern": r"model\.fit\(\s*X_test", "errorType": "用错数据集",
                 "explanation": "你正在使用测试集训练模型。测试集应保留到评估阶段。",
                 "suggestion": "请改用 X_train 和 y_train"},
                {"pattern": r"model\.fit\(\s*X\s*,\s*y\s*\)", "errorType": "未拆分训练",
                 "explanation": "训练时使用 X、y 包含了测试样本，会导致评估失真。",
                 "suggestion": "使用 X_train, y_train"},
            ],
            "evaluator": {
                "requiredCalls": ["model.fit"],
                "customCheck": "hasattr(model, 'tree_')",
            },
            "expectedOutput": {"type": "silent"},
            "score": 8,
        },
        # ---- Step 9: 模型预测 ----
        {
            "id": "step-9",
            "title": "用测试集做预测",
            "objective": "使用 predict() 对 X_test 做预测。",
            "why": "训练好的模型可以对新样本做预测，这是机器学习最终目的。",
            "explanation": "`model.predict(X_test)` 返回每个测试样本的预测标签。",
            "knowledgePoints": ["predict"],
            "functionDocs": [
                {"name": "Estimator.predict", "signature": "model.predict(X)", "description": "对新样本做预测。"},
            ],
            "task": "请补全：使用 predict 对 X_test 预测，把结果保存为 y_pred。",
            "starterCode": (
                "import pandas as pd\n"
                "import numpy as np\n"
                "from sklearn.model_selection import train_test_split\n"
                "from sklearn.tree import DecisionTreeClassifier\n"
                "\n"
                "data = pd.read_csv(\"iris.csv\")\n"
                "X = data.drop(\"species\", axis=1)\n"
                "y = data[\"species\"]\n"
                "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\n"
                "model = DecisionTreeClassifier(max_depth=3, random_state=42)\n"
                "model.fit(X_train, y_train)\n"
                "\n"
                "# 第 9 步：使用训练好的模型对 X_test 做预测\n"
                "y_pred = model.____(____)\n"
            ),
            "referenceAnswer": "y_pred = model.predict(X_test)",
            "hints": [
                {"level": 1, "content": "predict 方法接收新样本的特征数据。"},
                {"level": 2, "content": "model.predict 需要传入 X_test。"},
                {"level": 3, "content": "y_pred = model.predict(X_test)"},
            ],
            "commonErrors": [
                {"pattern": r"model\.predict\(\s*X_train", "errorType": "使用训练集",
                 "explanation": "在测试集上预测才有意义，训练集上永远是 100% 正确。",
                 "suggestion": "使用 X_test"},
                {"pattern": r"model\.fit\(X_test", "errorType": "未训练就预测",
                 "explanation": "请确认你已经先调用 model.fit 训练了模型。",
                 "suggestion": "先 fit 再 predict"},
            ],
            "evaluator": {
                "requiredVariables": ["y_pred"],
                "customCheck": "hasattr(y_pred, '__len__') and len(y_pred) == len(X_test)",
            },
            "expectedOutput": {"type": "silent"},
            "score": 8,
        },
        # ---- Step 10: 评估模型 ----
        {
            "id": "step-10",
            "title": "计算模型准确率",
            "objective": "使用 accuracy_score 计算预测准确率。",
            "why": "准确率 = 预测正确数 / 总样本数，是分类任务最直观的指标。",
            "explanation": "`accuracy_score(y_test, y_pred)` 返回 0~1 之间的小数。",
            "knowledgePoints": ["accuracy_score", "模型评估"],
            "functionDocs": [
                {"name": "accuracy_score", "signature": "accuracy_score(y_true, y_pred)", "description": "计算分类准确率。"},
            ],
            "task": "计算 y_test 与 y_pred 的准确率，把结果保存为 acc。",
            "starterCode": (
                "import pandas as pd\n"
                "import numpy as np\n"
                "from sklearn.model_selection import train_test_split\n"
                "from sklearn.tree import DecisionTreeClassifier\n"
                "from sklearn.metrics import accuracy_score\n"
                "\n"
                "data = pd.read_csv(\"iris.csv\")\n"
                "X = data.drop(\"species\", axis=1)\n"
                "y = data[\"species\"]\n"
                "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\n"
                "model = DecisionTreeClassifier(max_depth=3, random_state=42)\n"
                "model.fit(X_train, y_train)\n"
                "y_pred = model.predict(X_test)\n"
                "\n"
                "# 第 10 步：计算准确率\n"
                "acc = ____(y_test, ____)\n"
                "print(\"准确率:\", acc)\n"
            ),
            "referenceAnswer": "acc = accuracy_score(y_test, y_pred)",
            "hints": [
                {"level": 1, "content": "sklearn.metrics 提供了多种评估函数。"},
                {"level": 2, "content": "使用 accuracy_score 函数。"},
                {"level": 3, "content": "acc = accuracy_score(y_test, y_pred)"},
            ],
            "commonErrors": [
                {"pattern": r"accuracy_score\(\s*y_pred", "errorType": "参数顺序",
                 "explanation": "第一个参数应该是真实标签 y_test，第二个才是 y_pred。",
                 "suggestion": "accuracy_score(y_test, y_pred)"},
                {"pattern": r"acc\s*=\s*0\.\d+", "errorType": "硬编码",
                 "explanation": "不要硬编码结果，应该使用函数计算。",
                 "suggestion": "使用 accuracy_score()"},
            ],
            "evaluator": {
                "requiredCalls": ["accuracy_score"],
                "expectedVariableNumeric": {"acc": {"min": 0.6, "max": 1.01}},
            },
            "expectedOutput": {"type": "metric", "metricName": "准确率"},
            "score": 10,
        },
        # ---- Step 11: 决策树可视化 ----
        {
            "id": "step-11",
            "title": "可视化决策树",
            "objective": "使用 plot_tree 画出决策树。",
            "why": "决策树最大的优点是可解释，看一眼树结构就能理解分类规则。",
            "explanation": (
                "使用 `sklearn.tree.plot_tree` 配合 `matplotlib.pyplot.show` 画图。\n"
                "- `feature_names=X.columns` 显示特征名\n"
                "- `class_names=model.classes_` 显示类别\n"
                "- `filled=True` 用颜色区分不同类别"
            ),
            "knowledgePoints": ["plot_tree", "matplotlib 可视化"],
            "functionDocs": [
                {"name": "plot_tree", "signature": "plot_tree(model, feature_names, class_names, filled=True)",
                 "description": "可视化决策树。"},
            ],
            "task": "画出决策树。运行后页面会展示树形图。",
            "starterCode": (
                "import pandas as pd\n"
                "import numpy as np\n"
                "import matplotlib.pyplot as plt\n"
                "from sklearn.model_selection import train_test_split\n"
                "from sklearn.tree import DecisionTreeClassifier, plot_tree\n"
                "\n"
                "data = pd.read_csv(\"iris.csv\")\n"
                "X = data.drop(\"species\", axis=1)\n"
                "y = data[\"species\"]\n"
                "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\n"
                "model = DecisionTreeClassifier(max_depth=3, random_state=42)\n"
                "model.fit(X_train, y_train)\n"
                "\n"
                "# 第 11 步：可视化决策树\n"
                "plt.figure(figsize=(12, 8))\n"
                "plot_tree(\n"
                "    model,\n"
                "    feature_names=X.columns,\n"
                "    class_names=model.classes_,\n"
                "    filled=True\n"
                ")\n"
                "plt.title(\"Decision Tree for Iris\")\n"
                "plt.tight_layout()\n"
            ),
            "referenceAnswer": (
                "plt.figure(figsize=(12, 8))\n"
                "plot_tree(\n"
                "    model,\n"
                "    feature_names=X.columns,\n"
                "    class_names=model.classes_,\n"
                "    filled=True\n"
                ")\n"
                "plt.title(\"Decision Tree for Iris\")\n"
                "plt.tight_layout()"
            ),
            "hints": [
                {"level": 1, "content": "sklearn 提供了 plot_tree 函数画决策树。"},
                {"level": 2, "content": "需要 plt.figure 创建画布。"},
                {"level": 3, "content": "plt.figure() + plot_tree(...) + plt.tight_layout()"},
            ],
            "commonErrors": [
                {"pattern": r"plot_tree\([^)]*X_train", "errorType": "传入错误对象",
                 "explanation": "plot_tree 应该传入 model。",
                 "suggestion": "plot_tree(model, ...)"},
                {"pattern": r"plt\.show\(\)", "errorType": "运行正常但无需调用",
                 "explanation": "本沙箱会自动保存 plt 中的所有图像。plt.show 可保留也可省略。",
                 "suggestion": "保持代码原样"},
            ],
            "evaluator": {
                "requiredCalls": ["plot_tree"],
                "expectedCharts": {"minCount": 1},
            },
            "expectedOutput": {"type": "chart", "title": "Decision Tree"},
            "score": 10,
        },
    ],
    "finalChallenge": {
        "id": "decision_tree_iris_challenge",
        "title": "挑战任务：使用决策树完成葡萄酒分类",
        "description": (
            "现在你已经掌握了完整的决策树分类流程。下面进入挑战模式：\n\n"
            "请使用 wine.csv 数据集独立完成一个决策树分类项目，**不再提供模板**。\n"
            "要求：\n"
            "1. 读取 wine.csv\n"
            "2. 划分特征 X（除了 target 以外的所有列）和标签 y（target）\n"
            "3. 按 80/20 划分训练集/测试集\n"
            "4. 创建决策树（max_depth 自定，但需 ≥3 且 ≤10）\n"
            "5. 训练、预测、计算准确率（acc 变量）\n"
            "6. 输出 print(f\"准确率: {acc:.4f}\")\n"
        ),
        "starterCode": "",
        "referenceAnswer": (
            "import pandas as pd\n"
            "from sklearn.model_selection import train_test_split\n"
            "from sklearn.tree import DecisionTreeClassifier\n"
            "from sklearn.metrics import accuracy_score\n"
            "\n"
            "data = pd.read_csv(\"wine.csv\")\n"
            "X = data.drop(\"target\", axis=1)\n"
            "y = data[\"target\"]\n"
            "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\n"
            "model = DecisionTreeClassifier(max_depth=5, random_state=42)\n"
            "model.fit(X_train, y_train)\n"
            "y_pred = model.predict(X_test)\n"
            "acc = accuracy_score(y_test, y_pred)\n"
            "print(f\"准确率: {acc:.4f}\")\n"
        ),
        "evaluator": {
            "requiredVariables": ["X", "y", "model", "y_pred", "acc"],
            "expectedVariableNumeric": {"acc": {"min": 0.6, "max": 1.01}},
        },
        "score": 30,
    },
}

# ===========================================================================
# 2. K 近邻分类（精简版，使用同一份鸢尾花数据）
# ===========================================================================

K_NEAREST_IRIS = {
    "id": "k_nearest_iris",
    "title": "使用 K 近邻完成鸢尾花分类",
    "description": (
        "K 近邻（K-Nearest Neighbors, KNN）是一种简单而直观的分类算法："
        "一个新样本的类别由它最近的 K 个邻居「投票」决定。"
    ),
    "difficulty": "beginner",
    "category": "分类算法",
    "estimatedMinutes": 30,
    "tags": ["KNN", "分类", "sklearn"],
    "prerequisites": ["python_basic", "pandas_basic"],
    "objectives": [
        "理解 KNN 算法的核心思想",
        "使用 sklearn.neighbors.KNeighborsClassifier",
        "理解 n_neighbors 参数的作用",
    ],
    "dataset": IRIS_DATASET,
    "relatedExercises": [
        {"id": "decision_tree_iris", "title": "使用决策树完成鸢尾花分类", "relation": "同类算法"},
    ],
    "steps": [
        {
            "id": "step-1",
            "title": "导入工具库",
            "objective": "导入 pandas、numpy 和 KNeighborsClassifier。",
            "why": "KNN 算法在 sklearn.neighbors 模块中。",
            "explanation": "使用 `from sklearn.neighbors import KNeighborsClassifier` 导入。",
            "knowledgePoints": ["from import", "sklearn.neighbors"],
            "functionDocs": [],
            "task": "导入 pandas (别名 pd) 和 KNeighborsClassifier。",
            "starterCode": "# 第 1 步：导入工具库\nimport ____ as pd\nfrom sklearn.neighbors import ____\n",
            "referenceAnswer": (
                "import pandas as pd\n"
                "from sklearn.neighbors import KNeighborsClassifier"
            ),
            "hints": [
                {"level": 1, "content": "用 import ... as 给模块起别名。"},
                {"level": 2, "content": "pandas 别名是 pd；KNN 在 sklearn.neighbors 中。"},
                {"level": 3, "content": "import pandas as pd\nfrom sklearn.neighbors import KNeighborsClassifier"},
            ],
            "commonErrors": [
                {"pattern": r"from\s+sklearn\s+import\s+KNeighbors", "errorType": "导入路径错误",
                 "explanation": "KNN 应该在 sklearn.neighbors 子模块中。",
                 "suggestion": "from sklearn.neighbors import KNeighborsClassifier"},
            ],
            "evaluator": {
                "requiredImports": ["pandas", "sklearn"],
                "requiredAliases": {"pandas": "pd"},
            },
            "expectedOutput": {"type": "silent"},
            "score": 8,
        },
        {
            "id": "step-2",
            "title": "加载并划分数据",
            "objective": "读取 iris.csv 并按 80/20 划分。",
            "why": "数据准备是建模的前提。",
            "explanation": "和决策树课程相同的流程：read_csv → drop → train_test_split。",
            "knowledgePoints": ["pd.read_csv", "train_test_split"],
            "functionDocs": [],
            "task": "读取 iris.csv，划分 X/y 和训练/测试集。",
            "starterCode": (
                "import pandas as pd\n"
                "from sklearn.neighbors import KNeighborsClassifier\n"
                "from sklearn.model_selection import train_test_split\n"
                "\n"
                "data = pd.read_csv(\"iris.csv\")\n"
                "X = data.drop(\"species\", axis=1)\n"
                "y = data[\"species\"]\n"
                "\n"
                "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\n"
            ),
            "referenceAnswer": (
                "import pandas as pd\n"
                "from sklearn.neighbors import KNeighborsClassifier\n"
                "from sklearn.model_selection import train_test_split\n"
                "\n"
                "data = pd.read_csv(\"iris.csv\")\n"
                "X = data.drop(\"species\", axis=1)\n"
                "y = data[\"species\"]\n"
                "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\n"
            ),
            "hints": [
                {"level": 1, "content": "标准的数据准备流程。"},
                {"level": 2, "content": "使用 pd.read_csv + train_test_split。"},
                {"level": 3, "content": "data = pd.read_csv('iris.csv')\nX = data.drop('species', axis=1)\ny = data['species']"},
            ],
            "commonErrors": [],
            "evaluator": {
                "requiredVariables": ["X_train", "X_test", "y_train", "y_test"],
            },
            "expectedOutput": {"type": "silent"},
            "score": 8,
        },
        {
            "id": "step-3",
            "title": "创建并训练 KNN 模型",
            "objective": "设置 n_neighbors=3，训练模型。",
            "why": "n_neighbors 是 KNN 最关键的参数。",
            "explanation": "KNN 实际上不需要显式「训练」过程，但 sklearn 仍然提供 fit 接口用于存储训练数据。",
            "knowledgePoints": ["n_neighbors", "fit"],
            "functionDocs": [],
            "task": "创建 model = KNeighborsClassifier(n_neighbors=3)，并 fit。",
            "starterCode": (
                "import pandas as pd\n"
                "from sklearn.neighbors import KNeighborsClassifier\n"
                "from sklearn.model_selection import train_test_split\n"
                "\n"
                "data = pd.read_csv(\"iris.csv\")\n"
                "X = data.drop(\"species\", axis=1)\n"
                "y = data[\"species\"]\n"
                "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\n"
                "\n"
                "# 第 3 步：创建 KNN 模型，n_neighbors=3\n"
                "model = KNeighborsClassifier(n_neighbors=____)\n"
                "model.fit(X_train, y_train)\n"
            ),
            "referenceAnswer": "model = KNeighborsClassifier(n_neighbors=3)",
            "hints": [
                {"level": 1, "content": "n_neighbors 决定看几个最近邻。"},
                {"level": 2, "content": "KNN 常用 n_neighbors=3 或 5。"},
                {"level": 3, "content": "model = KNeighborsClassifier(n_neighbors=3)"},
            ],
            "commonErrors": [
                {"pattern": r"n_neighbors\s*=\s*0", "errorType": "邻居数不能为 0",
                 "explanation": "n_neighbors 必须 ≥ 1。",
                 "suggestion": "使用 n_neighbors=3"},
            ],
            "evaluator": {
                "requiredVariables": ["model"],
                "variableTypes": {"model": "KNeighborsClassifier"},
                "customCheck": "hasattr(model, 'n_neighbors') and model.n_neighbors == 3",
            },
            "expectedOutput": {"type": "silent"},
            "score": 10,
        },
        {
            "id": "step-4",
            "title": "预测与评估",
            "objective": "在测试集上预测并计算准确率。",
            "why": "评估模型在测试集上的真实表现。",
            "explanation": "和决策树课程相同。",
            "knowledgePoints": ["predict", "accuracy_score"],
            "functionDocs": [],
            "task": "预测并计算准确率 acc。",
            "starterCode": (
                "import pandas as pd\n"
                "from sklearn.neighbors import KNeighborsClassifier\n"
                "from sklearn.model_selection import train_test_split\n"
                "from sklearn.metrics import accuracy_score\n"
                "\n"
                "data = pd.read_csv(\"iris.csv\")\n"
                "X = data.drop(\"species\", axis=1)\n"
                "y = data[\"species\"]\n"
                "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\n"
                "model = KNeighborsClassifier(n_neighbors=3)\n"
                "model.fit(X_train, y_train)\n"
                "\n"
                "# 第 4 步：预测和评估\n"
                "y_pred = model.predict(X_test)\n"
                "acc = accuracy_score(y_test, y_pred)\n"
                "print(f\"KNN 准确率: {acc:.4f}\")\n"
            ),
            "referenceAnswer": (
                "y_pred = model.predict(X_test)\n"
                "acc = accuracy_score(y_test, y_pred)\n"
                "print(f\"KNN 准确率: {acc:.4f}\")"
            ),
            "hints": [
                {"level": 1, "content": "predict + accuracy_score。"},
                {"level": 2, "content": "顺序：y_pred = model.predict(X_test)，然后 acc = accuracy_score(y_test, y_pred)。"},
                {"level": 3, "content": "y_pred = model.predict(X_test)\nacc = accuracy_score(y_test, y_pred)"},
            ],
            "commonErrors": [],
            "evaluator": {
                "requiredCalls": ["accuracy_score"],
                "expectedVariableNumeric": {"acc": {"min": 0.6, "max": 1.01}},
            },
            "expectedOutput": {"type": "metric", "metricName": "准确率"},
            "score": 10,
        },
    ],
    "finalChallenge": {
        "id": "k_nearest_iris_challenge",
        "title": "挑战：探索不同 K 值",
        "description": (
            "尝试用 K=1, 3, 5, 7 训练 KNN 模型，比较它们的准确率，找出最优 K。\n"
            "在最终代码中：\n"
            "1. 循环 K = [1, 3, 5, 7]\n"
            "2. 每次训练一个 KNN 模型并记录准确率到 scores 列表\n"
            "3. 找出 scores 中的最大值赋给 best_acc\n"
            "4. print(f\"最优 K 值准确率: {best_acc:.4f}\")"
        ),
        "starterCode": "",
        "referenceAnswer": (
            "import pandas as pd\n"
            "from sklearn.neighbors import KNeighborsClassifier\n"
            "from sklearn.model_selection import train_test_split\n"
            "from sklearn.metrics import accuracy_score\n"
            "\n"
            "data = pd.read_csv(\"iris.csv\")\n"
            "X = data.drop(\"species\", axis=1)\n"
            "y = data[\"species\"]\n"
            "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\n"
            "scores = []\n"
            "for k in [1, 3, 5, 7]:\n"
            "    m = KNeighborsClassifier(n_neighbors=k)\n"
            "    m.fit(X_train, y_train)\n"
            "    pred = m.predict(X_test)\n"
            "    scores.append(accuracy_score(y_test, pred))\n"
            "best_acc = max(scores)\n"
            "print(f\"最优 K 值准确率: {best_acc:.4f}\")\n"
        ),
        "evaluator": {
            "requiredVariables": ["scores", "best_acc"],
            "expectedVariableNumeric": {"best_acc": {"min": 0.6, "max": 1.01}},
        },
        "score": 25,
    },
}


# ===========================================================================
# 3. 随机森林 + 葡萄酒（精简版）
# ===========================================================================

RANDOM_FOREST_WINE = {
    "id": "random_forest_wine",
    "title": "使用随机森林完成葡萄酒分类",
    "description": "随机森林是多棵决策树的「投票集成」，通常比单棵决策树更稳健。",
    "difficulty": "intermediate",
    "category": "分类算法",
    "estimatedMinutes": 35,
    "tags": ["随机森林", "集成学习", "分类"],
    "prerequisites": ["decision_tree_iris"],
    "objectives": [
        "理解集成学习思想",
        "使用 RandomForestClassifier",
        "理解 n_estimators 参数",
    ],
    "dataset": WINE_DATASET,
    "relatedExercises": [
        {"id": "decision_tree_iris", "title": "使用决策树完成鸢尾花分类", "relation": "基础单棵决策树"},
    ],
    "steps": [
        {
            "id": "step-1",
            "title": "导入工具库并加载数据",
            "objective": "导入 RandomForestClassifier 并加载 wine.csv。",
            "why": "随机森林在 sklearn.ensemble 模块中。",
            "explanation": "使用 `from sklearn.ensemble import RandomForestClassifier`。",
            "knowledgePoints": ["sklearn.ensemble"],
            "functionDocs": [],
            "task": "导入需要的库并加载 wine.csv，划分 X/y。",
            "starterCode": (
                "import pandas as pd\n"
                "from sklearn.model_selection import train_test_split\n"
                "from sklearn.ensemble import RandomForestClassifier\n"
                "from sklearn.metrics import accuracy_score\n"
                "\n"
                "data = pd.read_csv(\"wine.csv\")\n"
                "X = data.drop(\"target\", axis=1)\n"
                "y = data[\"target\"]\n"
                "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\n"
            ),
            "referenceAnswer": (
                "import pandas as pd\n"
                "from sklearn.model_selection import train_test_split\n"
                "from sklearn.ensemble import RandomForestClassifier\n"
                "from sklearn.metrics import accuracy_score\n"
                "data = pd.read_csv(\"wine.csv\")\n"
                "X = data.drop(\"target\", axis=1)\n"
                "y = data[\"target\"]\n"
                "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\n"
            ),
            "hints": [
                {"level": 1, "content": "RandomForestClassifier 在 sklearn.ensemble 中。"},
                {"level": 2, "content": "wine 数据集标签是 target 列。"},
                {"level": 3, "content": "代码见左侧完整示例。"},
            ],
            "commonErrors": [],
            "evaluator": {
                "requiredVariables": ["X", "y", "X_train", "X_test", "y_train", "y_test"],
            },
            "expectedOutput": {"type": "silent"},
            "score": 8,
        },
        {
            "id": "step-2",
            "title": "创建并训练随机森林",
            "objective": "设置 n_estimators=100，训练模型。",
            "why": "n_estimators 决定森林里有多少棵树。",
            "explanation": "n_estimators 越大模型越稳定，但训练时间也更长。",
            "knowledgePoints": ["n_estimators", "集成学习"],
            "functionDocs": [],
            "task": "创建 model = RandomForestClassifier(n_estimators=100, random_state=42) 并训练。",
            "starterCode": (
                "import pandas as pd\n"
                "from sklearn.model_selection import train_test_split\n"
                "from sklearn.ensemble import RandomForestClassifier\n"
                "from sklearn.metrics import accuracy_score\n"
                "\n"
                "data = pd.read_csv(\"wine.csv\")\n"
                "X = data.drop(\"target\", axis=1)\n"
                "y = data[\"target\"]\n"
                "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\n"
                "\n"
                "# 第 2 步：创建并训练随机森林\n"
                "model = RandomForestClassifier(n_estimators=____, random_state=42)\n"
                "model.fit(X_train, y_train)\n"
            ),
            "referenceAnswer": "model = RandomForestClassifier(n_estimators=100, random_state=42)",
            "hints": [
                {"level": 1, "content": "n_estimators 决定树的数量。"},
                {"level": 2, "content": "常用 100 或 200。"},
                {"level": 3, "content": "n_estimators=100"},
            ],
            "commonErrors": [
                {"pattern": r"n_estimators\s*=\s*0", "errorType": "树数为 0",
                 "explanation": "n_estimators 必须 ≥ 1。",
                 "suggestion": "使用 n_estimators=100"},
            ],
            "evaluator": {
                "requiredVariables": ["model"],
                "variableTypes": {"model": "RandomForestClassifier"},
            },
            "expectedOutput": {"type": "silent"},
            "score": 10,
        },
        {
            "id": "step-3",
            "title": "评估并可视化特征重要性",
            "objective": "计算准确率，并用条形图展示特征重要性。",
            "why": "随机森林可以输出每个特征的重要性，方便我们做特征选择。",
            "explanation": "model.feature_importances_ 返回一个数组，matplotlib.barh 可以画水平条形图。",
            "knowledgePoints": ["feature_importances_", "matplotlib.barh"],
            "functionDocs": [],
            "task": "计算 acc，并绘制特征重要性条形图。",
            "starterCode": (
                "import pandas as pd\n"
                "import matplotlib.pyplot as plt\n"
                "from sklearn.model_selection import train_test_split\n"
                "from sklearn.ensemble import RandomForestClassifier\n"
                "from sklearn.metrics import accuracy_score\n"
                "\n"
                "data = pd.read_csv(\"wine.csv\")\n"
                "X = data.drop(\"target\", axis=1)\n"
                "y = data[\"target\"]\n"
                "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\n"
                "model = RandomForestClassifier(n_estimators=100, random_state=42)\n"
                "model.fit(X_train, y_train)\n"
                "\n"
                "y_pred = model.predict(X_test)\n"
                "acc = accuracy_score(y_test, y_pred)\n"
                "print(f\"准确率: {acc:.4f}\")\n"
                "\n"
                "# 第 3 步：可视化特征重要性\n"
                "import numpy as np\n"
                "importances = model.feature_importances_\n"
                "idx = np.argsort(importances)\n"
                "plt.figure(figsize=(8, 6))\n"
                "plt.barh(range(len(idx)), importances[idx])\n"
                "plt.yticks(range(len(idx)), [X.columns[i] for i in idx])\n"
                "plt.title(\"Feature Importance (Random Forest)\")\n"
                "plt.tight_layout()\n"
            ),
            "referenceAnswer": (
                "y_pred = model.predict(X_test)\n"
                "acc = accuracy_score(y_test, y_pred)\n"
                "print(f\"准确率: {acc:.4f}\")\n"
                "importances = model.feature_importances_\n"
                "idx = np.argsort(importances)\n"
                "plt.figure(figsize=(8, 6))\n"
                "plt.barh(range(len(idx)), importances[idx])\n"
                "plt.yticks(range(len(idx)), [X.columns[i] for i in idx])\n"
                "plt.title(\"Feature Importance (Random Forest)\")\n"
                "plt.tight_layout()\n"
            ),
            "hints": [
                {"level": 1, "content": "sklearn 模型通常带 feature_importances_。"},
                {"level": 2, "content": "使用 plt.barh 画水平条形图。"},
                {"level": 3, "content": "见参考代码。"},
            ],
            "commonErrors": [],
            "evaluator": {
                "requiredCalls": ["accuracy_score"],
                "expectedCharts": {"minCount": 1},
                "expectedVariableNumeric": {"acc": {"min": 0.6, "max": 1.01}},
            },
            "expectedOutput": {"type": "chart", "title": "Feature Importance"},
            "score": 12,
        },
    ],
    "finalChallenge": {
        "id": "random_forest_wine_challenge",
        "title": "挑战：调整 n_estimators 找到最佳棵树数",
        "description": (
            "尝试 n_estimators = [10, 50, 100, 200]，分别训练随机森林，"
            "把每次的准确率存入 accs 列表，最后 print 最佳准确率 best_acc。"
        ),
        "starterCode": "",
        "referenceAnswer": (
            "import pandas as pd\n"
            "from sklearn.model_selection import train_test_split\n"
            "from sklearn.ensemble import RandomForestClassifier\n"
            "from sklearn.metrics import accuracy_score\n"
            "\n"
            "data = pd.read_csv(\"wine.csv\")\n"
            "X = data.drop(\"target\", axis=1)\n"
            "y = data[\"target\"]\n"
            "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\n"
            "accs = []\n"
            "for n in [10, 50, 100, 200]:\n"
            "    m = RandomForestClassifier(n_estimators=n, random_state=42)\n"
            "    m.fit(X_train, y_train)\n"
            "    accs.append(accuracy_score(y_test, m.predict(X_test)))\n"
            "best_acc = max(accs)\n"
            "print(f\"最佳准确率: {best_acc:.4f}\")\n"
        ),
        "evaluator": {
            "requiredVariables": ["accs", "best_acc"],
            "expectedVariableNumeric": {"best_acc": {"min": 0.6, "max": 1.01}},
        },
        "score": 25,
    },
}


# ===========================================================================
# 4. 线性回归 + 糖尿病（精简版）
# ===========================================================================

LINEAR_REGRESSION_HOUSING = {
    "id": "linear_regression_housing",
    "title": "使用线性回归预测糖尿病进展",
    "description": "线性回归是预测连续数值的经典算法。本课程用它预测糖尿病的量化指标。",
    "difficulty": "beginner",
    "category": "回归算法",
    "estimatedMinutes": 25,
    "tags": ["线性回归", "回归", "sklearn"],
    "prerequisites": ["python_basic"],
    "objectives": [
        "理解回归任务和分类任务的区别",
        "使用 LinearRegression 模型",
        "使用 MSE / RMSE 评估回归模型",
    ],
    "dataset": DIABETES_DATASET,
    "relatedExercises": [
        {"id": "decision_tree_iris", "title": "决策树分类", "relation": "对比：分类 vs 回归"},
    ],
    "steps": [
        {
            "id": "step-1",
            "title": "导入工具库并加载数据",
            "objective": "导入 LinearRegression 并加载 diabetes.csv。",
            "why": "LinearRegression 在 sklearn.linear_model 中。",
            "explanation": "回归任务的目标是连续数值，与分类的离散标签不同。",
            "knowledgePoints": ["sklearn.linear_model"],
            "functionDocs": [],
            "task": "导入所需库，加载 diabetes.csv，划分 X/y。",
            "starterCode": (
                "import pandas as pd\n"
                "from sklearn.model_selection import train_test_split\n"
                "from sklearn.linear_model import LinearRegression\n"
                "from sklearn.metrics import mean_squared_error\n"
                "\n"
                "data = pd.read_csv(\"diabetes.csv\")\n"
                "X = data.drop(\"target\", axis=1)\n"
                "y = data[\"target\"]\n"
                "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\n"
            ),
            "referenceAnswer": (
                "import pandas as pd\n"
                "from sklearn.model_selection import train_test_split\n"
                "from sklearn.linear_model import LinearRegression\n"
                "from sklearn.metrics import mean_squared_error\n"
                "data = pd.read_csv(\"diabetes.csv\")\n"
                "X = data.drop(\"target\", axis=1)\n"
                "y = data[\"target\"]\n"
                "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\n"
            ),
            "hints": [
                {"level": 1, "content": "LinearRegression 在 sklearn.linear_model。"},
                {"level": 2, "content": "用 mean_squared_error 评估回归模型。"},
                {"level": 3, "content": "见参考代码。"},
            ],
            "commonErrors": [],
            "evaluator": {
                "requiredVariables": ["X_train", "X_test", "y_train", "y_test"],
            },
            "expectedOutput": {"type": "silent"},
            "score": 8,
        },
        {
            "id": "step-2",
            "title": "训练并预测",
            "objective": "训练线性回归模型，对 X_test 做预测。",
            "why": "回归模型同样使用 fit / predict。",
            "explanation": "和分类模型一样，fit 训练，predict 预测。",
            "knowledgePoints": ["fit", "predict"],
            "functionDocs": [],
            "task": "创建 model = LinearRegression()，fit 后预测 y_pred。",
            "starterCode": (
                "import pandas as pd\n"
                "from sklearn.model_selection import train_test_split\n"
                "from sklearn.linear_model import LinearRegression\n"
                "from sklearn.metrics import mean_squared_error\n"
                "\n"
                "data = pd.read_csv(\"diabetes.csv\")\n"
                "X = data.drop(\"target\", axis=1)\n"
                "y = data[\"target\"]\n"
                "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\n"
                "\n"
                "model = LinearRegression()\n"
                "model.fit(X_train, y_train)\n"
                "y_pred = model.predict(X_test)\n"
            ),
            "referenceAnswer": "y_pred = model.predict(X_test)",
            "hints": [
                {"level": 1, "content": "LinearRegression() 无需传参。"},
                {"level": 2, "content": "调用 model.predict(X_test)。"},
                {"level": 3, "content": "y_pred = model.predict(X_test)"},
            ],
            "commonErrors": [],
            "evaluator": {
                "requiredVariables": ["model", "y_pred"],
                "variableTypes": {"model": "LinearRegression"},
            },
            "expectedOutput": {"type": "silent"},
            "score": 10,
        },
        {
            "id": "step-3",
            "title": "评估回归模型（MSE / RMSE）",
            "objective": "计算 MSE 和 RMSE 评估模型。",
            "why": "回归任务使用 MSE（均方误差）或 RMSE。",
            "explanation": "MSE = mean((y - y_pred) ** 2)；RMSE = sqrt(MSE)。",
            "knowledgePoints": ["mean_squared_error", "RMSE"],
            "functionDocs": [],
            "task": "计算 mse 和 rmse，print 出来。",
            "starterCode": (
                "import pandas as pd\n"
                "from sklearn.model_selection import train_test_split\n"
                "from sklearn.linear_model import LinearRegression\n"
                "from sklearn.metrics import mean_squared_error\n"
                "\n"
                "data = pd.read_csv(\"diabetes.csv\")\n"
                "X = data.drop(\"target\", axis=1)\n"
                "y = data[\"target\"]\n"
                "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\n"
                "model = LinearRegression()\n"
                "model.fit(X_train, y_train)\n"
                "y_pred = model.predict(X_test)\n"
                "\n"
                "mse = mean_squared_error(y_test, y_pred)\n"
                "import numpy as np\n"
                "rmse = np.sqrt(mse)\n"
                "print(f\"MSE: {mse:.2f}, RMSE: {rmse:.2f}\")\n"
            ),
            "referenceAnswer": (
                "mse = mean_squared_error(y_test, y_pred)\n"
                "rmse = np.sqrt(mse)\n"
                "print(f\"MSE: {mse:.2f}, RMSE: {rmse:.2f}\")\n"
            ),
            "hints": [
                {"level": 1, "content": "mean_squared_error 在 sklearn.metrics。"},
                {"level": 2, "content": "用 np.sqrt 取平方根得到 RMSE。"},
                {"level": 3, "content": "mse = mean_squared_error(y_test, y_pred)\nrmse = np.sqrt(mse)"},
            ],
            "commonErrors": [],
            "evaluator": {
                "requiredCalls": ["mean_squared_error"],
                "expectedVariableNumeric": {"mse": {"min": 1000, "max": 10000}},
            },
            "expectedOutput": {"type": "metric", "metricName": "MSE / RMSE"},
            "score": 10,
        },
    ],
    "finalChallenge": {
        "id": "linear_regression_challenge",
        "title": "挑战：比较线性回归和决策树回归",
        "description": (
            "在同一份 diabetes 数据上：\n"
            "1. 训练 LinearRegression 得到 pred_lr\n"
            "2. 训练 DecisionTreeRegressor(max_depth=5) 得到 pred_tree\n"
            "3. 分别计算 MSE → mse_lr, mse_tree\n"
            "4. print 两者中较小的 MSE：min(mse_lr, mse_tree)"
        ),
        "starterCode": "",
        "referenceAnswer": (
            "import pandas as pd\n"
            "import numpy as np\n"
            "from sklearn.model_selection import train_test_split\n"
            "from sklearn.linear_model import LinearRegression\n"
            "from sklearn.tree import DecisionTreeRegressor\n"
            "from sklearn.metrics import mean_squared_error\n"
            "\n"
            "data = pd.read_csv(\"diabetes.csv\")\n"
            "X = data.drop(\"target\", axis=1)\n"
            "y = data[\"target\"]\n"
            "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\n"
            "lr = LinearRegression().fit(X_train, y_train)\n"
            "tr = DecisionTreeRegressor(max_depth=5, random_state=42).fit(X_train, y_train)\n"
            "mse_lr = mean_squared_error(y_test, lr.predict(X_test))\n"
            "mse_tree = mean_squared_error(y_test, tr.predict(X_test))\n"
            "print(f\"LR MSE: {mse_lr:.2f}, Tree MSE: {mse_tree:.2f}, min: {min(mse_lr, mse_tree):.2f}\")\n"
        ),
        "evaluator": {
            "requiredCalls": ["mean_squared_error"],
            "expectedVariableNumeric": {"mse_lr": {"min": 1000, "max": 10000}},
        },
        "score": 25,
    },
}


# ===========================================================================
# 5. DBSCAN 聚类（精简版）
# ===========================================================================

DBSCAN_DEMO = {
    "id": "dbscan_demo",
    "title": "使用 DBSCAN 完成聚类分析",
    "description": "DBSCAN 是基于密度的聚类算法，可以发现任意形状的簇并识别噪声点。",
    "difficulty": "intermediate",
    "category": "聚类算法",
    "estimatedMinutes": 30,
    "tags": ["DBSCAN", "聚类", "无监督"],
    "prerequisites": ["python_basic"],
    "objectives": [
        "理解无监督学习",
        "使用 DBSCAN 聚类",
        "理解 eps 和 min_samples 参数",
    ],
    "dataset": IRIS_DATASET,
    "relatedExercises": [
        {"id": "k_nearest_iris", "title": "KNN 分类", "relation": "对比：监督 vs 无监督"},
    ],
    "steps": [
        {
            "id": "step-1",
            "title": "导入并准备数据",
            "objective": "导入 DBSCAN 并加载 iris.csv（只用特征列）。",
            "why": "聚类是无监督学习，只需要 X。",
            "explanation": "DBSCAN 在 sklearn.cluster 中。",
            "knowledgePoints": ["sklearn.cluster", "无监督学习"],
            "functionDocs": [],
            "task": "导入 DBSCAN 并准备特征数据。",
            "starterCode": (
                "import pandas as pd\n"
                "from sklearn.cluster import DBSCAN\n"
                "from sklearn.preprocessing import StandardScaler\n"
                "\n"
                "data = pd.read_csv(\"iris.csv\")\n"
                "X = data.drop(\"species\", axis=1)\n"
                "X_scaled = StandardScaler().fit_transform(X)\n"
            ),
            "referenceAnswer": (
                "import pandas as pd\n"
                "from sklearn.cluster import DBSCAN\n"
                "from sklearn.preprocessing import StandardScaler\n"
                "data = pd.read_csv(\"iris.csv\")\n"
                "X = data.drop(\"species\", axis=1)\n"
                "X_scaled = StandardScaler().fit_transform(X)\n"
            ),
            "hints": [
                {"level": 1, "content": "DBSCAN 对距离敏感，需要先标准化。"},
                {"level": 2, "content": "使用 StandardScaler。"},
                {"level": 3, "content": "X_scaled = StandardScaler().fit_transform(X)"},
            ],
            "commonErrors": [
                {"pattern": r"DBSCAN\([^)]*n_clusters", "errorType": "DBSCAN 无 n_clusters",
                 "explanation": "DBSCAN 不需要指定簇数。",
                 "suggestion": "DBSCAN(eps=0.5, min_samples=5)"},
            ],
            "evaluator": {
                "requiredVariables": ["X_scaled"],
            },
            "expectedOutput": {"type": "silent"},
            "score": 8,
        },
        {
            "id": "step-2",
            "title": "聚类并可视化",
            "objective": "用 DBSCAN 聚类，并用散点图展示结果。",
            "why": "可视化是验证聚类结果的最直观方式。",
            "explanation": "DBSCAN 的 labels_ 数组：-1 表示噪声，其它数字表示簇编号。",
            "knowledgePoints": ["fit_predict", "matplotlib.scatter"],
            "functionDocs": [],
            "task": "用 DBSCAN 聚类，并画散点图。",
            "starterCode": (
                "import pandas as pd\n"
                "import matplotlib.pyplot as plt\n"
                "from sklearn.cluster import DBSCAN\n"
                "from sklearn.preprocessing import StandardScaler\n"
                "\n"
                "data = pd.read_csv(\"iris.csv\")\n"
                "X = data.drop(\"species\", axis=1)\n"
                "X_scaled = StandardScaler().fit_transform(X)\n"
                "\n"
                "db = DBSCAN(eps=0.6, min_samples=5)\n"
                "labels = db.fit_predict(X_scaled)\n"
                "print(\"簇标签:\", labels[:30])\n"
                "print(\"簇数（不含噪声）:\", len(set(labels)) - (1 if -1 in labels else 0))\n"
                "\n"
                "plt.figure(figsize=(8, 6))\n"
                "plt.scatter(X_scaled[:, 0], X_scaled[:, 1], c=labels, cmap='viridis', s=30)\n"
                "plt.title(\"DBSCAN Clustering\")\n"
                "plt.xlabel(X.columns[0])\n"
                "plt.ylabel(X.columns[1])\n"
                "plt.tight_layout()\n"
            ),
            "referenceAnswer": (
                "db = DBSCAN(eps=0.6, min_samples=5)\n"
                "labels = db.fit_predict(X_scaled)\n"
                "plt.scatter(X_scaled[:, 0], X_scaled[:, 1], c=labels, cmap='viridis', s=30)\n"
            ),
            "hints": [
                {"level": 1, "content": "DBSCAN 的 fit_predict 返回簇标签。"},
                {"level": 2, "content": "用 plt.scatter 的 c 参数给点上色。"},
                {"level": 3, "content": "labels = db.fit_predict(X_scaled)"},
            ],
            "commonErrors": [],
            "evaluator": {
                "requiredCalls": ["DBSCAN", "fit_predict"],
                "expectedCharts": {"minCount": 1},
            },
            "expectedOutput": {"type": "chart", "title": "DBSCAN Clustering"},
            "score": 12,
        },
    ],
    "finalChallenge": {
        "id": "dbscan_challenge",
        "title": "挑战：探索不同 eps",
        "description": "尝试 eps = 0.3, 0.5, 0.7, 1.0，分别聚类并统计每种参数下「非噪声样本数」(>=0)，最后 print 列表。",
        "starterCode": "",
        "referenceAnswer": (
            "import pandas as pd\n"
            "from sklearn.cluster import DBSCAN\n"
            "from sklearn.preprocessing import StandardScaler\n"
            "\n"
            "data = pd.read_csv(\"iris.csv\")\n"
            "X = data.drop(\"species\", axis=1)\n"
            "X_scaled = StandardScaler().fit_transform(X)\n"
            "non_noise = []\n"
            "for eps in [0.3, 0.5, 0.7, 1.0]:\n"
            "    labels = DBSCAN(eps=eps, min_samples=5).fit_predict(X_scaled)\n"
            "    non_noise.append(int((labels != -1).sum()))\n"
            "print(\"非噪声样本数:\", non_noise)\n"
        ),
        "evaluator": {
            "requiredCalls": ["DBSCAN"],
            "expectedVariableNumeric": {"non_noise": {"minLen": 4, "maxLen": 4}},
        },
        "score": 20,
    },
}


# ===========================================================================
# 6. 探索性数据分析：相关性分析（精简版）
# ===========================================================================

CORRELATION_ANALYSIS = {
    "id": "correlation_analysis",
    "title": "探索性数据分析：相关性分析",
    "description": "用 pandas 和 matplotlib 探索特征之间的相关性，是数据挖掘项目的标准前奏。",
    "difficulty": "beginner",
    "category": "数据分析",
    "estimatedMinutes": 20,
    "tags": ["EDA", "相关性", "热力图"],
    "prerequisites": ["pandas_basic"],
    "objectives": [
        "使用 corr() 计算相关系数",
        "使用 seaborn.heatmap 画热力图",
        "理解相关系数的含义",
    ],
    "dataset": IRIS_DATASET,
    "relatedExercises": [],
    "steps": [
        {
            "id": "step-1",
            "title": "加载数据并计算相关系数",
            "objective": "使用 corr() 算出数值列相关系数矩阵。",
            "why": "相关分析是特征选择的基础。",
            "explanation": "data.corr() 默认使用皮尔逊相关系数，范围 [-1, 1]。",
            "knowledgePoints": ["DataFrame.corr"],
            "functionDocs": [],
            "task": "读取 iris.csv 并计算 corr_matrix。",
            "starterCode": (
                "import pandas as pd\n"
                "\n"
                "data = pd.read_csv(\"iris.csv\")\n"
                "# 只保留数值列（去掉 species）\n"
                "numeric_data = data.drop(\"species\", axis=1)\n"
                "corr_matrix = numeric_data.____()\n"
                "print(corr_matrix)\n"
            ),
            "referenceAnswer": "corr_matrix = numeric_data.corr()",
            "hints": [
                {"level": 1, "content": "DataFrame 有 corr 方法。"},
                {"level": 2, "content": "调用 numeric_data.corr()。"},
                {"level": 3, "content": "numeric_data.corr()"},
            ],
            "commonErrors": [
                {"pattern": r"data\.corr\(\)", "errorType": "包含非数值列",
                 "explanation": "species 是字符串，不能计算相关系数。",
                 "suggestion": "先 drop(\"species\", axis=1) 再 corr"},
            ],
            "evaluator": {
                "requiredCalls": ["numeric_data.corr"],
                "requiredVariables": ["corr_matrix"],
            },
            "expectedOutput": {"type": "silent"},
            "score": 8,
        },
        {
            "id": "step-2",
            "title": "用热力图可视化",
            "objective": "用 seaborn.heatmap 画相关系数热力图。",
            "why": "热力图让相关性关系一目了然。",
            "explanation": "seaborn.heatmap(corr_matrix, annot=True) 中 annot=True 会在格子里显示数值。",
            "knowledgePoints": ["seaborn.heatmap"],
            "functionDocs": [],
            "task": "用 seaborn 画热力图。",
            "starterCode": (
                "import pandas as pd\n"
                "import matplotlib.pyplot as plt\n"
                "import seaborn as sns\n"
                "\n"
                "data = pd.read_csv(\"iris.csv\")\n"
                "numeric_data = data.drop(\"species\", axis=1)\n"
                "corr_matrix = numeric_data.corr()\n"
                "\n"
                "plt.figure(figsize=(8, 6))\n"
                "sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt=\".2f\")\n"
                "plt.title(\"Iris Feature Correlation\")\n"
                "plt.tight_layout()\n"
            ),
            "referenceAnswer": (
                "plt.figure(figsize=(8, 6))\n"
                "sns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt=\".2f\")\n"
                "plt.title(\"Iris Feature Correlation\")\n"
                "plt.tight_layout()\n"
            ),
            "hints": [
                {"level": 1, "content": "seaborn.heatmap 是常用热力图函数。"},
                {"level": 2, "content": "用 plt.figure 先创建画布。"},
                {"level": 3, "content": "sns.heatmap(corr_matrix, annot=True)"},
            ],
            "commonErrors": [],
            "evaluator": {
                "requiredCalls": ["sns.heatmap"],
                "expectedCharts": {"minCount": 1},
            },
            "expectedOutput": {"type": "chart", "title": "Correlation Heatmap"},
            "score": 12,
        },
    ],
    "finalChallenge": {
        "id": "correlation_challenge",
        "title": "挑战：找出与 target 相关性最强的特征",
        "description": "在 diabetes 数据上：找出与 target 相关性绝对值最大的特征名（字符串），保存到 best_feature 变量。",
        "starterCode": "",
        "referenceAnswer": (
            "import pandas as pd\n"
            "data = pd.read_csv(\"diabetes.csv\")\n"
            "corr = data.corr()[\"target\"].drop(\"target\")\n"
            "best_feature = corr.abs().idxmax()\n"
            "print(f\"最强相关特征: {best_feature}, 相关系数: {corr[best_feature]:.3f}\")\n"
        ),
        "evaluator": {
            "requiredVariables": ["best_feature"],
        },
        "score": 20,
    },
}


# ===========================================================================
# 7. 泰坦尼克号 + 逻辑回归（精简版）
# ===========================================================================

TITANIC_LOGISTIC = {
    "id": "titanic_logistic",
    "title": "使用逻辑回归预测泰坦尼克号生还",
    "description": "用 sklearn 的逻辑回归模型预测泰坦尼克号乘客是否生还（二分类）。",
    "difficulty": "beginner",
    "category": "分类算法",
    "estimatedMinutes": 25,
    "tags": ["逻辑回归", "二分类", "泰坦尼克"],
    "prerequisites": ["pandas_basic"],
    "objectives": [
        "理解二分类",
        "使用 LogisticRegression",
        "对类别特征做编码",
    ],
    "dataset": TITANIC_DATASET,
    "relatedExercises": [
        {"id": "decision_tree_iris", "title": "决策树分类", "relation": "同为分类"},
    ],
    "steps": [
        {
            "id": "step-1",
            "title": "加载并预处理数据",
            "objective": "读取 titanic.csv 并把 Sex 编码为 0/1。",
            "why": "sklearn 不接受字符串，需要先编码类别特征。",
            "explanation": "使用 map({'male': 0, 'female': 1}) 把 Sex 转换为数字。",
            "knowledgePoints": ["类别编码", "Series.map"],
            "functionDocs": [],
            "task": "把 Sex 列编码为数字。",
            "starterCode": (
                "import pandas as pd\n"
                "from sklearn.model_selection import train_test_split\n"
                "from sklearn.linear_model import LogisticRegression\n"
                "from sklearn.metrics import accuracy_score\n"
                "\n"
                "data = pd.read_csv(\"titanic.csv\")\n"
                "data[\"Sex\"] = data[\"Sex\"].____({\"male\": 0, \"female\": 1})\n"
                "data = data.dropna()\n"
                "X = data.drop(\"survived\", axis=1)\n"
                "y = data[\"survived\"]\n"
                "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\n"
            ),
            "referenceAnswer": "data[\"Sex\"] = data[\"Sex\"].map({\"male\": 0, \"female\": 1})",
            "hints": [
                {"level": 1, "content": "用 Series.map 字典替换。"},
                {"level": 2, "content": "data['Sex'].map({...})。"},
                {"level": 3, "content": "data['Sex'].map({'male': 0, 'female': 1})"},
            ],
            "commonErrors": [
                {"pattern": r"\.replace\(", "errorType": "应该用 map",
                 "explanation": "虽然 replace 也能用，但本任务指定用 map。",
                 "suggestion": "data['Sex'].map({'male': 0, 'female': 1})"},
            ],
            "evaluator": {
                "requiredVariables": ["X", "y"],
            },
            "expectedOutput": {"type": "silent"},
            "score": 8,
        },
        {
            "id": "step-2",
            "title": "训练逻辑回归并评估",
            "objective": "用 LogisticRegression 训练并计算准确率。",
            "why": "逻辑回归是二分类的经典模型。",
            "explanation": "LogisticRegression() 默认参数即可用于大多数二分类任务。",
            "knowledgePoints": ["LogisticRegression"],
            "functionDocs": [],
            "task": "训练逻辑回归并计算 acc。",
            "starterCode": (
                "import pandas as pd\n"
                "from sklearn.model_selection import train_test_split\n"
                "from sklearn.linear_model import LogisticRegression\n"
                "from sklearn.metrics import accuracy_score\n"
                "\n"
                "data = pd.read_csv(\"titanic.csv\")\n"
                "data[\"Sex\"] = data[\"Sex\"].map({\"male\": 0, \"female\": 1})\n"
                "data = data.dropna()\n"
                "X = data.drop(\"survived\", axis=1)\n"
                "y = data[\"survived\"]\n"
                "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\n"
                "\n"
                "model = LogisticRegression(max_iter=1000)\n"
                "model.fit(X_train, y_train)\n"
                "y_pred = model.predict(X_test)\n"
                "acc = accuracy_score(y_test, y_pred)\n"
                "print(f\"准确率: {acc:.4f}\")\n"
            ),
            "referenceAnswer": (
                "model = LogisticRegression(max_iter=1000)\n"
                "model.fit(X_train, y_train)\n"
                "acc = accuracy_score(y_test, model.predict(X_test))\n"
            ),
            "hints": [
                {"level": 1, "content": "LogisticRegression 需要 max_iter 防止未收敛。"},
                {"level": 2, "content": "流程：fit → predict → accuracy_score。"},
                {"level": 3, "content": "model = LogisticRegression(max_iter=1000)"},
            ],
            "commonErrors": [
                {"pattern": r"max_iter\s*=\s*\d{1,2}\b", "errorType": "迭代次数过少",
                 "explanation": "max_iter 太小时模型可能不收敛。",
                 "suggestion": "使用 max_iter=1000"},
            ],
            "evaluator": {
                "requiredCalls": ["accuracy_score"],
                "expectedVariableNumeric": {"acc": {"min": 0.5, "max": 1.01}},
            },
            "expectedOutput": {"type": "metric", "metricName": "准确率"},
            "score": 10,
        },
    ],
    "finalChallenge": {
        "id": "titanic_challenge",
        "title": "挑战：比较多个模型",
        "description": (
            "在同一份 titanic 数据上：训练 LogisticRegression、DecisionTreeClassifier、RandomForestClassifier 三种模型，"
            "把准确率存入 accs 列表（按顺序），最后 print 最高准确率 best_acc。"
        ),
        "starterCode": "",
        "referenceAnswer": (
            "import pandas as pd\n"
            "from sklearn.model_selection import train_test_split\n"
            "from sklearn.linear_model import LogisticRegression\n"
            "from sklearn.tree import DecisionTreeClassifier\n"
            "from sklearn.ensemble import RandomForestClassifier\n"
            "from sklearn.metrics import accuracy_score\n"
            "\n"
            "data = pd.read_csv(\"titanic.csv\")\n"
            "data[\"Sex\"] = data[\"Sex\"].map({\"male\": 0, \"female\": 1})\n"
            "data = data.dropna()\n"
            "X = data.drop(\"survived\", axis=1)\n"
            "y = data[\"survived\"]\n"
            "X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\n"
            "accs = []\n"
            "for clf in [LogisticRegression(max_iter=1000), DecisionTreeClassifier(random_state=42), RandomForestClassifier(n_estimators=100, random_state=42)]:\n"
            "    clf.fit(X_train, y_train)\n"
            "    accs.append(accuracy_score(y_test, clf.predict(X_test)))\n"
            "best_acc = max(accs)\n"
            "print(f\"三种模型准确率: {accs}, 最高: {best_acc:.4f}\")\n"
        ),
        "evaluator": {
            "requiredVariables": ["accs", "best_acc"],
            "expectedVariableNumeric": {"best_acc": {"min": 0.5, "max": 1.01}},
        },
        "score": 25,
    },
}


# ===========================================================================
# 课程目录（供 API 检索 / 推荐）
# ===========================================================================

LESSONS: Dict[str, Dict[str, Any]] = {
    "decision_tree_iris": DECISION_TREE_IRIS,
    "k_nearest_iris": K_NEAREST_IRIS,
    "random_forest_wine": RANDOM_FOREST_WINE,
    "linear_regression_housing": LINEAR_REGRESSION_HOUSING,
    "dbscan_demo": DBSCAN_DEMO,
    "correlation_analysis": CORRELATION_ANALYSIS,
    "titanic_logistic": TITANIC_LOGISTIC,
    **MODULE_LESSONS,
}


# 课程索引（用于"编程课程"列表展示）
LESSON_INDEX: List[Dict[str, Any]] = [
    # 数据基础
    {"id": "data-python-1", "title": "Python 基础：变量与数据类型", "category": "数据基础", "difficulty": "beginner", "status": "planned", "estimatedMinutes": 25},
    {"id": "data-python-2", "title": "Python 基础：列表、字典与循环", "category": "数据基础", "difficulty": "beginner", "status": "planned", "estimatedMinutes": 30},
    {"id": "data-numpy-1", "title": "NumPy 数组基础", "category": "数据基础", "difficulty": "beginner", "status": "planned", "estimatedMinutes": 25},
    {"id": "data-pandas-1", "title": "pandas 读取 CSV 数据", "category": "数据基础", "difficulty": "beginner", "status": "planned", "estimatedMinutes": 20},
    {"id": "data-pandas-2", "title": "DataFrame 基本操作", "category": "数据基础", "difficulty": "beginner", "status": "planned", "estimatedMinutes": 25},
    {"id": "data-pandas-3", "title": "数据筛选和排序", "category": "数据基础", "difficulty": "beginner", "status": "planned", "estimatedMinutes": 25},
    {"id": "data-clean-1", "title": "缺失值处理", "category": "数据基础", "difficulty": "intermediate", "status": "planned", "estimatedMinutes": 25},
    {"id": "data-clean-2", "title": "重复值处理", "category": "数据基础", "difficulty": "intermediate", "status": "planned", "estimatedMinutes": 20},
    {"id": "data-clean-3", "title": "异常值处理", "category": "数据基础", "difficulty": "intermediate", "status": "planned", "estimatedMinutes": 25},
    {"id": "data-scaler-1", "title": "数据标准化与归一化", "category": "数据基础", "difficulty": "intermediate", "status": "planned", "estimatedMinutes": 25},
    # 数据分析
    {"id": "eda-stats-1", "title": "描述性统计分析", "category": "数据分析", "difficulty": "beginner", "status": "planned", "estimatedMinutes": 25},
    {"id": "eda-groupby-1", "title": "数据分组与聚合", "category": "数据分析", "difficulty": "intermediate", "status": "planned", "estimatedMinutes": 25},
    {"id": CORRELATION_ANALYSIS["id"], "title": CORRELATION_ANALYSIS["title"], "category": "数据分析", "difficulty": "beginner", "status": "ready", "estimatedMinutes": CORRELATION_ANALYSIS["estimatedMinutes"]},
    {"id": "eda-viz-1", "title": "数据可视化基础", "category": "数据分析", "difficulty": "beginner", "status": "planned", "estimatedMinutes": 30},
    {"id": "eda-dist-1", "title": "特征分布分析", "category": "数据分析", "difficulty": "intermediate", "status": "planned", "estimatedMinutes": 25},
    # 分类
    {"id": "clf-knn-1", "title": "K 近邻分类", "category": "分类算法", "difficulty": "beginner", "status": "ready", "lessonId": K_NEAREST_IRIS["id"], "estimatedMinutes": K_NEAREST_IRIS["estimatedMinutes"]},
    {"id": "clf-tree-1", "title": "决策树分类", "category": "分类算法", "difficulty": "beginner", "status": "ready", "lessonId": DECISION_TREE_IRIS["id"], "estimatedMinutes": DECISION_TREE_IRIS["estimatedMinutes"]},
    {"id": "clf-nb-1", "title": "朴素贝叶斯分类", "category": "分类算法", "difficulty": "intermediate", "status": "planned", "estimatedMinutes": 25},
    {"id": "clf-lr-1", "title": "逻辑回归分类", "category": "分类算法", "difficulty": "beginner", "status": "ready", "lessonId": TITANIC_LOGISTIC["id"], "estimatedMinutes": TITANIC_LOGISTIC["estimatedMinutes"]},
    {"id": "clf-svm-1", "title": "支持向量机分类", "category": "分类算法", "difficulty": "advanced", "status": "planned", "estimatedMinutes": 30},
    {"id": "clf-rf-1", "title": "随机森林分类", "category": "分类算法", "difficulty": "intermediate", "status": "ready", "lessonId": RANDOM_FOREST_WINE["id"], "estimatedMinutes": RANDOM_FOREST_WINE["estimatedMinutes"]},
    # 回归
    {"id": "reg-lin-1", "title": "线性回归", "category": "回归算法", "difficulty": "beginner", "status": "ready", "lessonId": LINEAR_REGRESSION_HOUSING["id"], "estimatedMinutes": LINEAR_REGRESSION_HOUSING["estimatedMinutes"]},
    {"id": "reg-mul-1", "title": "多元线性回归", "category": "回归算法", "difficulty": "intermediate", "status": "planned", "estimatedMinutes": 25},
    {"id": "reg-tree-1", "title": "决策树回归", "category": "回归算法", "difficulty": "intermediate", "status": "planned", "estimatedMinutes": 25},
    {"id": "reg-rf-1", "title": "随机森林回归", "category": "回归算法", "difficulty": "intermediate", "status": "planned", "estimatedMinutes": 30},
    # 聚类
    {"id": "clu-kmeans-1", "title": "K-Means 聚类", "category": "聚类算法", "difficulty": "intermediate", "status": "planned", "estimatedMinutes": 30},
    {"id": "clu-hier-1", "title": "层次聚类", "category": "聚类算法", "difficulty": "intermediate", "status": "planned", "estimatedMinutes": 30},
    {"id": "clu-dbscan-1", "title": "DBSCAN 聚类", "category": "聚类算法", "difficulty": "intermediate", "status": "ready", "lessonId": DBSCAN_DEMO["id"], "estimatedMinutes": DBSCAN_DEMO["estimatedMinutes"]},
    # 关联规则
    {"id": "rule-apriori-1", "title": "Apriori 算法", "category": "关联规则", "difficulty": "advanced", "status": "planned", "estimatedMinutes": 35},
    {"id": "rule-mine-1", "title": "关联规则挖掘", "category": "关联规则", "difficulty": "advanced", "status": "planned", "estimatedMinutes": 35},
    # 模型评估
    {"id": "eval-clf-1", "title": "分类模型评估", "category": "模型评估", "difficulty": "intermediate", "status": "planned", "estimatedMinutes": 30},
    {"id": "eval-reg-1", "title": "回归模型评估", "category": "模型评估", "difficulty": "intermediate", "status": "planned", "estimatedMinutes": 30},
    {"id": "eval-cv-1", "title": "交叉验证", "category": "模型评估", "difficulty": "intermediate", "status": "planned", "estimatedMinutes": 25},
    {"id": "eval-grid-1", "title": "参数调优（GridSearchCV）", "category": "模型评估", "difficulty": "advanced", "status": "planned", "estimatedMinutes": 30},
    {"id": "eval-overfit-1", "title": "过拟合和欠拟合分析", "category": "模型评估", "difficulty": "advanced", "status": "planned", "estimatedMinutes": 30},
]

# 旧目录中的 planned 项只是产品占位，不应出现在学生的“写代码”页面。
# 这里按 15 个知识模块重新生成目录，确保列表中的每张卡片都能进入、运行和判题。
_EXISTING_LESSON_MODULES = {
    "correlation_analysis": "m04-eda-visualization",
    "decision_tree_iris": "m08-decision-tree",
    "k_nearest_iris": "m09-classical-classification",
    "titanic_logistic": "m09-classical-classification",
    "linear_regression_housing": "m10-regression",
    "random_forest_wine": "m11-ensemble-neural-network",
    "dbscan_demo": "m13-clustering",
}

for _lesson_id, _module_id in _EXISTING_LESSON_MODULES.items():
    _module_order, _module_title = MODULE_META[_module_id]
    LESSONS[_lesson_id].update({
        "moduleId": _module_id,
        "moduleOrder": _module_order,
        "moduleTitle": _module_title,
        "category": _module_title,
    })

LESSON_INDEX = sorted([
    {
        "id": lesson["id"],
        "lessonId": lesson["id"],
        "title": lesson["title"],
        "description": lesson.get("description", ""),
        "category": f"M{lesson['moduleOrder']:02d} {lesson['moduleTitle']}",
        "moduleId": lesson["moduleId"],
        "moduleOrder": lesson["moduleOrder"],
        "moduleTitle": lesson["moduleTitle"],
        "difficulty": lesson.get("difficulty", "beginner"),
        "status": "ready",
        "estimatedMinutes": lesson.get("estimatedMinutes", 30),
        "stepCount": len(lesson.get("steps", [])),
    }
    for lesson in LESSONS.values()
], key=lambda item: (item["moduleOrder"], item["title"]))


def get_lesson(lesson_id: str) -> Optional[Dict[str, Any]]:
    return LESSONS.get(lesson_id)


def list_lessons(category: Optional[str] = None) -> List[Dict[str, Any]]:
    if category:
        return [l for l in LESSON_INDEX if l.get("category") == category]
    return list(LESSON_INDEX)


# ===========================================================================
# 自动评测引擎
# ===========================================================================

def _safe_eval_user_code(code: str, evaluator: Dict[str, Any]) -> Dict[str, Any]:
    """
    在 AST 层面对用户代码做静态分析，提取：
    - imports
    - function calls（带参数名）
    - variable assignments
    - 调用了哪些 estimator 类

    返回结构：{
        "imports": {module: [names]},
        "calls": [(func_name, args)],
        "assignments": {var_name: ast_node}
    }
    """
    tree = ast.parse(code, mode="exec")
    result = {
        "imports": {},
        "calls": [],
        "assignments": {},
        "call_to_methods": {},  # obj.method
        "call_kwargs": {},  # func_name -> {kw: value_literal}
    }
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                top = alias.name.split(".")[0]
                result["imports"].setdefault(top, []).append(alias.asname or alias.name)
        elif isinstance(node, ast.ImportFrom):
            module = (node.module or "").split(".")[0]
            for alias in node.names:
                result["imports"].setdefault(module, []).append(alias.asname or alias.name)
        elif isinstance(node, ast.Call):
            func_name = None
            if isinstance(node.func, ast.Name):
                func_name = node.func.id
                result["calls"].append(func_name)
            elif isinstance(node.func, ast.Attribute):
                try:
                    base = ast.unparse(node.func.value)
                except Exception:
                    base = ""
                func_name = f"{base}.{node.func.attr}" if base else node.func.attr
                result["call_to_methods"].setdefault(func_name, 0)
                result["call_to_methods"][func_name] += 1
            # 提取 kwargs 字面值
            if func_name and node.keywords:
                kws = {}
                for kw in node.keywords:
                    if isinstance(kw.value, ast.Constant):
                        kws[kw.arg] = kw.value.value
                if kws:
                    result["call_kwargs"].setdefault(func_name, []).append(kws)
        elif isinstance(node, ast.Assign):
            for target in node.targets:
                # 处理普通赋值 (a = 1) 和 tuple 赋值 (a, b = 1, 2)
                if isinstance(target, ast.Name):
                    result["assignments"][target.id] = node.value
                elif isinstance(target, ast.Tuple):
                    for elt in target.elts:
                        if isinstance(elt, ast.Name):
                            result["assignments"][elt.id] = node.value
                        elif isinstance(elt, ast.Tuple):
                            # 嵌套 tuple
                            for sub in elt.elts:
                                if isinstance(sub, ast.Name):
                                    result["assignments"][sub.id] = node.value
    return result


def evaluate_step(code: str, evaluator: Dict[str, Any]) -> Dict[str, Any]:
    """
    对单步代码做静态 + 运行后双重评测。

    返回 {
        "passed": bool,
        "score": 0-100,
        "feedback": str,
        "missingImports": [...],
        "missingCalls": [...],
        "forbiddenHits": [...],
        "customCheckPassed": bool,
        "checkDetails": [...]
    }
    """
    result = {
        "passed": True,
        "score": 100,
        "feedback": "通过",
        "missingImports": [],
        "missingCalls": [],
        "forbiddenHits": [],
        "customCheckPassed": True,
        "checkDetails": [],
    }

    # 0) 静态校验
    ok, msg = validate_code(code)
    if not ok:
        result["passed"] = False
        result["score"] = 0
        result["feedback"] = msg or "代码校验未通过"
        result["checkDetails"].append({"type": "validate", "ok": False, "message": msg})
        return result

    # 1) 解析 AST
    try:
        tree_info = _safe_eval_user_code(code, evaluator)
    except SyntaxError as e:
        result["passed"] = False
        result["score"] = 0
        result["feedback"] = f"语法错误: {e.msg}"
        return result

    # 2) 检查 import
    for imp in evaluator.get("requiredImports", []):
        if imp not in tree_info["imports"]:
            result["missingImports"].append(imp)
            result["passed"] = False

    # 3) 检查 alias
    for imp, alias in evaluator.get("requiredAliases", {}).items():
        if imp not in tree_info["imports"] or alias not in tree_info["imports"][imp]:
            result["missingImports"].append(f"{imp} as {alias}")
            result["passed"] = False

    # 4) 检查必要的 function call
    for call in evaluator.get("requiredCalls", []):
        # call 形如 "accuracy_score" 或 "data.head"
        if "." in call:
            if call not in tree_info["call_to_methods"]:
                result["missingCalls"].append(call)
                result["passed"] = False
        else:
            if call not in tree_info["calls"]:
                result["missingCalls"].append(call)
                result["passed"] = False

    # 5) 检查禁止调用
    for forbid in evaluator.get("forbiddenCalls", []):
        if forbid in tree_info["calls"]:
            result["forbiddenHits"].append(forbid)
            result["passed"] = False

    # 6) 检查必要变量
    assigned_vars = set(tree_info["assignments"].keys())
    for var in evaluator.get("requiredVariables", []):
        if var not in assigned_vars:
            result["missingCalls"].append(f"变量 {var} 未赋值")
            result["passed"] = False

    # 6.5) 检查函数调用的关键字参数值
    for spec in evaluator.get("requiredKwargValues", []):
        # spec: {"call": "train_test_split", "kwargs": {"test_size": 0.2}}
        target_call = spec["call"]
        expected_kwargs = spec["kwargs"]
        actual_calls = tree_info["call_kwargs"].get(target_call, [])
        if not actual_calls:
            result["missingCalls"].append(f"未调用 {target_call}")
            result["passed"] = False
            continue
        # 任一调用满足即可
        found_match = False
        for actual in actual_calls:
            if all(actual.get(k) == v for k, v in expected_kwargs.items()):
                found_match = True
                break
        if not found_match:
            # 提供具体的不匹配信息
            for actual in actual_calls:
                for k, v in expected_kwargs.items():
                    if k not in actual:
                        result["missingCalls"].append(f"{target_call} 缺少参数 {k}={v}")
                    elif actual[k] != v:
                        result["missingCalls"].append(
                            f"{target_call} 参数 {k} 应该是 {v}，你写的是 {actual[k]}"
                        )
            result["passed"] = False

    # 7) 反馈
    if not result["passed"]:
        details = []
        if result["missingImports"]:
            details.append(f"缺少导入: {', '.join(result['missingImports'])}")
        if result["missingCalls"]:
            details.append(f"缺少调用: {', '.join(result['missingCalls'])}")
        if result["forbiddenHits"]:
            details.append(f"禁止调用: {', '.join(result['forbiddenHits'])}")
        result["feedback"] = "；".join(details) or "代码未通过检查"
        result["score"] = 0

    return result
