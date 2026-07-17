"""按知识模块补充的可运行编程实训课程。"""
from __future__ import annotations

from typing import Any, Dict, List


MODULE_META = {
    "m01-introduction": (1, "数据挖掘导论与知识发现"),
    "m02-python-foundations": (2, "Python数据分析基础"),
    "m03-understanding-data": (3, "认识数据与统计基础"),
    "m04-eda-visualization": (4, "数据可视化与探索性数据分析"),
    "m05-data-preprocessing": (5, "数据预处理与特征工程"),
    "m06-data-warehouse-olap": (6, "数据仓库、数据立方体与OLAP"),
    "m07-modeling-evaluation": (7, "建模流程与模型评价"),
    "m08-decision-tree": (8, "分类基础与决策树"),
    "m09-classical-classification": (9, "经典分类算法"),
    "m10-regression": (10, "回归与数值预测"),
    "m11-ensemble-neural-network": (11, "集成学习与神经网络"),
    "m12-association-mining": (12, "关联分析与频繁模式挖掘"),
    "m13-clustering": (13, "聚类分析"),
    "m14-anomaly-text-mining": (14, "异常检测与扩展数据挖掘"),
    "m15-capstone": (15, "综合项目、解释、伦理与部署"),
}


def _step(
    step_id: str,
    title: str,
    objective: str,
    task: str,
    starter: str,
    answer: str,
    evaluator: Dict[str, Any],
    knowledge_points: List[str],
    score: int = 10,
) -> Dict[str, Any]:
    return {
        "id": step_id,
        "title": title,
        "objective": objective,
        "why": "把知识点落实为可复现代码，并通过变量与运行结果验证。",
        "explanation": objective,
        "knowledgePoints": knowledge_points,
        "functionDocs": [],
        "task": task,
        "starterCode": starter,
        "referenceAnswer": answer,
        "hints": [
            {"level": 1, "content": f"先明确本步输出：{objective}"},
            {"level": 2, "content": f"重点检查：{'、'.join(knowledge_points)}。"},
            {"level": 3, "content": "可查看参考答案，对照变量名和关键函数逐行检查。"},
        ],
        "commonErrors": [],
        "evaluator": evaluator,
        "expectedOutput": {"type": "structured"},
        "score": score,
    }


def _lesson(
    lesson_id: str,
    module_id: str,
    title: str,
    description: str,
    steps: List[Dict[str, Any]],
    challenge: Dict[str, Any],
    difficulty: str = "beginner",
    minutes: int = 30,
) -> Dict[str, Any]:
    order, module_title = MODULE_META[module_id]
    return {
        "id": lesson_id,
        "title": title,
        "description": description,
        "difficulty": difficulty,
        "category": module_title,
        "moduleId": module_id,
        "moduleOrder": order,
        "moduleTitle": module_title,
        "estimatedMinutes": minutes,
        "tags": [module_title, "Python", "可运行实训"],
        "prerequisites": [],
        "objectives": [step["objective"] for step in steps],
        "dataset": None,
        "relatedExercises": [],
        "steps": steps,
        "finalChallenge": challenge,
    }


M01_WORKFLOW = _lesson(
    "mining_workflow_iris", "m01-introduction", "用鸢尾花数据走通数据挖掘流程",
    "用真实数据完成数据理解与基线建模，建立从数据到可验证结论的完整流程观。",
    [
        _step("step-1", "数据理解与目标确认", "读取数据并确认样本规模、字段和类别分布。",
              "读取 iris.csv，保存 shape 和 class_counts。",
              "import pandas as pd\n\ndata = pd.read_csv('iris.csv')\n# TODO: 查看规模与类别分布\n",
              "import pandas as pd\n\ndata = pd.read_csv('iris.csv')\nshape = data.shape\nclass_counts = data['species'].value_counts()\nprint('数据规模:', shape)\nprint(class_counts)\n",
              {"requiredImports": ["pandas"], "requiredCalls": ["pd.read_csv", "data['species'].value_counts"],
               "requiredVariables": ["data", "shape", "class_counts"], "variableTypes": {"data": "DataFrame"}},
              ["业务目标", "数据理解", "类别分布"]),
        _step("step-2", "训练基线模型", "划分训练集与测试集，训练决策树并计算准确率。",
              "建立可复现的分类基线，保存 acc。", "# TODO: 完成基线模型\n",
              "import pandas as pd\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.metrics import accuracy_score\n\ndata = pd.read_csv('iris.csv')\nX = data.drop('species', axis=1)\ny = data['species']\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)\nmodel = DecisionTreeClassifier(max_depth=3, random_state=42)\nmodel.fit(X_train, y_train)\ny_pred = model.predict(X_test)\nacc = accuracy_score(y_test, y_pred)\nprint(f'基线准确率: {acc:.3f}')\n",
              {"requiredCalls": ["train_test_split", "DecisionTreeClassifier", "model.fit", "model.predict", "accuracy_score"],
               "requiredVariables": ["model", "y_pred", "acc"], "expectedVariableNumeric": {"acc": {"min": 0.7, "max": 1.01}}},
              ["训练测试划分", "基线模型", "准确率"], 12),
    ],
    {"id": "mining_workflow_challenge", "title": "挑战：形成可交付的建模结论",
     "description": "完成数据读取、划分、训练和评估，并把样本数、特征数、准确率保存到 report 字典。",
     "starterCode": "", "referenceAnswer": "import pandas as pd\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.metrics import accuracy_score\ndata = pd.read_csv('iris.csv')\nX = data.drop('species', axis=1)\ny = data['species']\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)\nmodel = DecisionTreeClassifier(max_depth=3, random_state=42).fit(X_train, y_train)\nacc = accuracy_score(y_test, model.predict(X_test))\nreport = {'samples': len(data), 'features': X.shape[1], 'accuracy': float(acc)}\nprint(report)\n",
     "evaluator": {"requiredVariables": ["report", "acc"], "expectedVariableNumeric": {"acc": {"min": 0.7}}}, "score": 20},
)


M02_PYTHON = _lesson(
    "python_data_foundations", "m02-python-foundations", "Python 数据处理基本功",
    "用列表、字典、函数和推导式完成可复用的数据处理。",
    [
        _step("step-1", "列表与字典统计", "使用列表和字典保存指标并计算平均值。",
              "计算 scores 的平均值，并生成 summary 字典。", "scores = [78, 85, 92, 88, 95]\n# TODO\n",
              "scores = [78, 85, 92, 88, 95]\naverage = sum(scores) / len(scores)\nsummary = {'count': len(scores), 'min': min(scores), 'max': max(scores), 'average': average}\nprint(summary)\n",
              {"requiredCalls": ["sum", "len", "min", "max"], "requiredVariables": ["scores", "average", "summary"],
               "expectedVariableNumeric": {"average": {"min": 80, "max": 100}}}, ["list", "dict", "聚合统计"]),
        _step("step-2", "函数与列表推导式", "编写最小-最大归一化函数并处理一组数值。",
              "定义 normalize(values)，输出 normalized。", "values = [10, 20, 30, 40]\n# TODO\n",
              "def normalize(values):\n    low, high = min(values), max(values)\n    span = high - low\n    return [(value - low) / span for value in values]\n\nvalues = [10, 20, 30, 40]\nnormalized = normalize(values)\nprint(normalized)\n",
              {"requiredCalls": ["min", "max", "normalize"], "requiredVariables": ["values", "normalized"],
               "variableTypes": {"normalized": "list"}}, ["函数", "列表推导式", "归一化"], 12),
    ],
    {"id": "python_foundations_challenge", "title": "挑战：实现描述统计函数",
     "description": "编写 describe(values)，返回 count、mean、min、max 四项统计结果。",
     "starterCode": "", "referenceAnswer": "def describe(values):\n    return {'count': len(values), 'mean': sum(values) / len(values), 'min': min(values), 'max': max(values)}\nvalues = [3, 5, 7, 9, 11]\nresult = describe(values)\nprint(result)\n",
     "evaluator": {"requiredCalls": ["describe", "len", "sum"], "requiredVariables": ["result"]}, "score": 20},
)


M03_STATISTICS = _lesson(
    "data_statistics_iris", "m03-understanding-data", "用统计量认识数据",
    "从描述统计和分组统计出发，正确理解变量分布与类别差异。",
    [
        _step("step-1", "描述性统计", "计算数值字段的描述统计表。", "读取 iris.csv，生成 summary。",
              "import pandas as pd\ndata = pd.read_csv('iris.csv')\n# TODO\n",
              "import pandas as pd\ndata = pd.read_csv('iris.csv')\nsummary = data.describe()\nprint(summary)\n",
              {"requiredCalls": ["pd.read_csv", "data.describe"], "requiredVariables": ["data", "summary"],
               "variableTypes": {"summary": "DataFrame"}}, ["均值", "标准差", "四分位数"]),
        _step("step-2", "按类别分组比较", "按 species 分组计算各数值特征均值。", "生成 species_mean。",
              "import pandas as pd\ndata = pd.read_csv('iris.csv')\n# TODO\n",
              "import pandas as pd\ndata = pd.read_csv('iris.csv')\nspecies_mean = data.groupby('species').mean(numeric_only=True)\nprint(species_mean)\n",
              {"requiredCalls": ["pd.read_csv", "data.groupby"], "requiredVariables": ["species_mean"],
               "variableTypes": {"species_mean": "DataFrame"}}, ["groupby", "组间差异", "均值"], 12),
    ],
    {"id": "statistics_challenge", "title": "挑战：用 IQR 识别异常值",
     "description": "计算 sepal_length 的 IQR 上下界，并统计界外样本数量 outlier_count。",
     "starterCode": "", "referenceAnswer": "import pandas as pd\ndata = pd.read_csv('iris.csv')\nq1 = data['sepal_length'].quantile(0.25)\nq3 = data['sepal_length'].quantile(0.75)\niqr = q3 - q1\nlower, upper = q1 - 1.5 * iqr, q3 + 1.5 * iqr\noutlier_count = int(((data['sepal_length'] < lower) | (data['sepal_length'] > upper)).sum())\nprint('异常值数量:', outlier_count)\n",
     "evaluator": {"requiredVariables": ["q1", "q3", "iqr", "outlier_count"],
                   "expectedVariableNumeric": {"outlier_count": {"min": 0, "max": 150}}}, "score": 20},
)


M05_PREPROCESSING = _lesson(
    "preprocessing_titanic", "m05-data-preprocessing", "泰坦尼克数据预处理与特征工程",
    "处理缺失值、类别变量和数值尺度，形成可供模型直接使用的数据。",
    [
        _step("step-1", "缺失值处理", "用中位数填补 Age，并验证处理后缺失数量。", "保存 missing_before 和 missing_after。",
              "import pandas as pd\ndata = pd.read_csv('titanic.csv')\n# TODO\n",
              "import pandas as pd\ndata = pd.read_csv('titanic.csv')\nmissing_before = int(data['Age'].isna().sum())\ndata['Age'] = data['Age'].fillna(data['Age'].median())\nmissing_after = int(data['Age'].isna().sum())\nprint(missing_before, missing_after)\n",
              {"requiredCalls": ["pd.read_csv", "data['Age'].fillna", "data['Age'].median"],
               "requiredVariables": ["missing_before", "missing_after"],
               "expectedVariableNumeric": {"missing_after": {"min": 0, "max": 0}}}, ["缺失值", "中位数填补", "数据质量"]),
        _step("step-2", "编码与标准化", "对 Sex 做独热编码，并标准化 Age 与 Fare。", "生成 processed。",
              "import pandas as pd\nfrom sklearn.preprocessing import StandardScaler\ndata = pd.read_csv('titanic.csv')\n# TODO\n",
              "import pandas as pd\nfrom sklearn.preprocessing import StandardScaler\ndata = pd.read_csv('titanic.csv')\ndata['Age'] = data['Age'].fillna(data['Age'].median())\nprocessed = pd.get_dummies(data, columns=['Sex'], drop_first=True, dtype=int)\nprocessed[['Age', 'Fare']] = StandardScaler().fit_transform(processed[['Age', 'Fare']])\nprint(processed.head())\n",
              {"requiredCalls": ["pd.get_dummies", "StandardScaler", "StandardScaler().fit_transform"],
               "requiredVariables": ["processed"], "variableTypes": {"processed": "DataFrame"}},
              ["独热编码", "StandardScaler", "特征工程"], 12),
    ],
    {"id": "preprocessing_challenge", "title": "挑战：构造可建模特征矩阵",
     "description": "完成缺失值处理、Sex 编码与特征标准化，输出 X、y 和 feature_count。",
     "starterCode": "", "referenceAnswer": "import pandas as pd\nfrom sklearn.preprocessing import StandardScaler\ndata = pd.read_csv('titanic.csv')\ndata['Age'] = data['Age'].fillna(data['Age'].median())\ndata = pd.get_dummies(data, columns=['Sex'], drop_first=True, dtype=int)\nX = data.drop('survived', axis=1)\ny = data['survived']\nX[['Age', 'Fare']] = StandardScaler().fit_transform(X[['Age', 'Fare']])\nfeature_count = X.shape[1]\nprint(X.head())\n",
     "evaluator": {"requiredVariables": ["X", "y", "feature_count"], "variableTypes": {"X": "DataFrame"},
                   "expectedVariableNumeric": {"feature_count": {"min": 4}}}, "score": 20},
    difficulty="intermediate", minutes=35,
)


SALES_CODE = """import pandas as pd
sales = pd.DataFrame({
    'region': ['华东', '华东', '华南', '华南', '华北', '华北', '华东', '华南'],
    'product': ['A', 'B', 'A', 'B', 'A', 'B', 'A', 'A'],
    'quarter': ['Q1', 'Q1', 'Q1', 'Q2', 'Q1', 'Q2', 'Q2', 'Q2'],
    'amount': [120, 80, 95, 110, 75, 90, 130, 105]
})
"""

M06_OLAP = _lesson(
    "olap_sales_cube", "m06-data-warehouse-olap", "用 pandas 实现数据立方体与 OLAP",
    "通过透视表、上卷、切片和切块理解多维分析操作。",
    [
        _step("step-1", "构建二维数据立方体", "按地区与产品汇总销售额，构建透视表 cube。", "生成 cube。",
              SALES_CODE + "# TODO: 构建数据立方体\n",
              SALES_CODE + "cube = pd.pivot_table(sales, values='amount', index='region', columns='product', aggfunc='sum', fill_value=0)\nprint(cube)\n",
              {"requiredCalls": ["pd.DataFrame", "pd.pivot_table"], "requiredVariables": ["sales", "cube"],
               "variableTypes": {"sales": "DataFrame", "cube": "DataFrame"}}, ["数据立方体", "pivot_table", "聚合"]),
        _step("step-2", "上卷与下钻", "按地区上卷汇总，并按地区和季度下钻。", "生成 region_rollup 和 drill_down。",
              SALES_CODE + "# TODO\n",
              SALES_CODE + "region_rollup = sales.groupby('region', as_index=False)['amount'].sum()\ndrill_down = sales.groupby(['region', 'quarter'], as_index=False)['amount'].sum()\nprint(region_rollup)\nprint(drill_down)\n",
              {"requiredCalls": ["sales.groupby"], "requiredVariables": ["region_rollup", "drill_down"],
               "variableTypes": {"region_rollup": "DataFrame", "drill_down": "DataFrame"}},
              ["roll-up", "drill-down", "groupby"], 12),
    ],
    {"id": "olap_challenge", "title": "挑战：完成切片与切块分析",
     "description": "切片得到 Q2 数据 q2_slice，再切块得到华东和华南的 A 产品 region_block。",
     "starterCode": "", "referenceAnswer": SALES_CODE + "q2_slice = sales[sales['quarter'] == 'Q2']\nregion_block = sales[(sales['region'].isin(['华东', '华南'])) & (sales['product'] == 'A')]\nprint(q2_slice)\nprint(region_block)\n",
     "evaluator": {"requiredVariables": ["q2_slice", "region_block"],
                   "variableTypes": {"q2_slice": "DataFrame", "region_block": "DataFrame"}}, "score": 20},
    difficulty="intermediate", minutes=30,
)


M07_EVALUATION = _lesson(
    "classification_evaluation", "m07-modeling-evaluation", "分类模型评估与交叉验证",
    "使用独立测试集、混淆矩阵、F1 和交叉验证评价模型，避免只看训练结果。",
    [
        _step("step-1", "测试集多指标评估", "计算 accuracy、macro-F1 和 confusion_matrix。", "生成 accuracy、f1、cm。",
              "# TODO: 完成测试集评估\n",
              "import pandas as pd\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import accuracy_score, f1_score, confusion_matrix\ndata = pd.read_csv('iris.csv')\nX, y = data.drop('species', axis=1), data['species']\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)\nmodel = LogisticRegression(max_iter=1000).fit(X_train, y_train)\ny_pred = model.predict(X_test)\naccuracy = accuracy_score(y_test, y_pred)\nf1 = f1_score(y_test, y_pred, average='macro')\ncm = confusion_matrix(y_test, y_pred)\nprint(accuracy, f1)\nprint(cm)\n",
              {"requiredCalls": ["accuracy_score", "f1_score", "confusion_matrix"],
               "requiredVariables": ["accuracy", "f1", "cm"],
               "expectedVariableNumeric": {"accuracy": {"min": 0.7}, "f1": {"min": 0.7}}},
              ["混淆矩阵", "准确率", "宏平均F1"]),
        _step("step-2", "交叉验证", "使用 5 折交叉验证得到均值与标准差。", "生成 cv_scores、cv_mean、cv_std。",
              "# TODO: 完成交叉验证\n",
              "import pandas as pd\nfrom sklearn.model_selection import cross_val_score\nfrom sklearn.tree import DecisionTreeClassifier\ndata = pd.read_csv('iris.csv')\nX, y = data.drop('species', axis=1), data['species']\nmodel = DecisionTreeClassifier(max_depth=3, random_state=42)\ncv_scores = cross_val_score(model, X, y, cv=5, scoring='accuracy')\ncv_mean = float(cv_scores.mean())\ncv_std = float(cv_scores.std())\nprint(cv_scores, cv_mean, cv_std)\n",
              {"requiredCalls": ["cross_val_score"], "requiredVariables": ["cv_scores", "cv_mean", "cv_std"],
               "expectedVariableNumeric": {"cv_mean": {"min": 0.7, "max": 1.01}}},
              ["K折交叉验证", "均值", "稳定性"], 12),
    ],
    {"id": "evaluation_challenge", "title": "挑战：比较两个分类模型",
     "description": "用相同的 5 折划分比较决策树和逻辑回归，把最佳模型名保存到 best_model。",
     "starterCode": "", "referenceAnswer": "import pandas as pd\nfrom sklearn.model_selection import cross_val_score\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.linear_model import LogisticRegression\ndata = pd.read_csv('iris.csv')\nX, y = data.drop('species', axis=1), data['species']\ntree_score = cross_val_score(DecisionTreeClassifier(max_depth=3, random_state=42), X, y, cv=5).mean()\nlr_score = cross_val_score(LogisticRegression(max_iter=1000), X, y, cv=5).mean()\nbest_model = '决策树' if tree_score >= lr_score else '逻辑回归'\nbest_score = float(max(tree_score, lr_score))\nprint(best_model, best_score)\n",
     "evaluator": {"requiredVariables": ["tree_score", "lr_score", "best_model", "best_score"],
                   "expectedVariableNumeric": {"best_score": {"min": 0.7}}}, "score": 20},
    difficulty="intermediate", minutes=35,
)


M11_MLP = _lesson(
    "mlp_wine", "m11-ensemble-neural-network", "用多层感知机完成葡萄酒分类",
    "理解神经网络建模前的标准化，以及隐藏层、迭代次数对分类效果的影响。",
    [
        _step("step-1", "标准化神经网络输入", "划分数据并使用 StandardScaler 标准化特征。", "生成 X_train_scaled 和 X_test_scaled。",
              "# TODO: 准备神经网络输入\n",
              "import pandas as pd\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.preprocessing import StandardScaler\ndata = pd.read_csv('wine.csv')\nX, y = data.drop('target', axis=1), data['target']\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)\nscaler = StandardScaler()\nX_train_scaled = scaler.fit_transform(X_train)\nX_test_scaled = scaler.transform(X_test)\nprint(X_train_scaled.shape, X_test_scaled.shape)\n",
              {"requiredCalls": ["StandardScaler", "scaler.fit_transform", "scaler.transform"],
               "requiredVariables": ["X_train_scaled", "X_test_scaled"],
               "variableTypes": {"X_train_scaled": "ndarray"}}, ["StandardScaler", "训练测试隔离", "特征尺度"]),
        _step("step-2", "训练多层感知机", "训练 MLPClassifier 并计算测试准确率。", "生成 mlp、y_pred 和 acc。",
              "# TODO: 训练 MLP\n",
              "import pandas as pd\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.preprocessing import StandardScaler\nfrom sklearn.neural_network import MLPClassifier\nfrom sklearn.metrics import accuracy_score\ndata = pd.read_csv('wine.csv')\nX, y = data.drop('target', axis=1), data['target']\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)\nscaler = StandardScaler()\nX_train_scaled = scaler.fit_transform(X_train)\nX_test_scaled = scaler.transform(X_test)\nmlp = MLPClassifier(hidden_layer_sizes=(32,), max_iter=1000, random_state=42)\nmlp.fit(X_train_scaled, y_train)\ny_pred = mlp.predict(X_test_scaled)\nacc = accuracy_score(y_test, y_pred)\nprint(acc)\n",
              {"requiredCalls": ["MLPClassifier", "mlp.fit", "mlp.predict", "accuracy_score"],
               "requiredVariables": ["mlp", "acc"], "expectedVariableNumeric": {"acc": {"min": 0.7}}},
              ["MLPClassifier", "隐藏层", "迭代优化"], 12),
    ],
    {"id": "mlp_challenge", "title": "挑战：比较两种隐藏层结构",
     "description": "比较 (16,) 与 (32, 16) 两种结构，把准确率存入 scores，并输出 best_acc。",
     "starterCode": "", "referenceAnswer": "import pandas as pd\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.preprocessing import StandardScaler\nfrom sklearn.neural_network import MLPClassifier\nfrom sklearn.metrics import accuracy_score\ndata = pd.read_csv('wine.csv')\nX, y = data.drop('target', axis=1), data['target']\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)\nscaler = StandardScaler()\nX_train = scaler.fit_transform(X_train)\nX_test = scaler.transform(X_test)\nscores = []\nfor layers in [(16,), (32, 16)]:\n    model = MLPClassifier(hidden_layer_sizes=layers, max_iter=1000, random_state=42).fit(X_train, y_train)\n    scores.append(accuracy_score(y_test, model.predict(X_test)))\nbest_acc = float(max(scores))\nprint(scores, best_acc)\n",
     "evaluator": {"requiredVariables": ["scores", "best_acc"], "expectedVariableNumeric": {"best_acc": {"min": 0.7}}}, "score": 20},
    difficulty="intermediate", minutes=35,
)


TRANSACTIONS_CODE = """from collections import Counter
transactions = [
    {'牛奶', '面包', '鸡蛋'}, {'牛奶', '面包'}, {'面包', '啤酒'},
    {'牛奶', '鸡蛋'}, {'牛奶', '面包', '啤酒'}, {'面包', '鸡蛋'}
]
"""

M12_ASSOCIATION = _lesson(
    "association_basket", "m12-association-mining", "购物篮频繁项集与关联规则",
    "不依赖黑盒库，从事务数据亲手计算支持度、置信度和提升度。",
    [
        _step("step-1", "计算一项集支持度", "统计每个商品出现次数并换算支持度。", "生成 item_support。",
              TRANSACTIONS_CODE + "# TODO\n",
              TRANSACTIONS_CODE + "counts = Counter(item for basket in transactions for item in basket)\nitem_support = {item: count / len(transactions) for item, count in counts.items()}\nprint(item_support)\n",
              {"requiredCalls": ["Counter", "len"], "requiredVariables": ["transactions", "counts", "item_support"],
               "variableTypes": {"item_support": "dict"}}, ["事务", "支持度", "频繁一项集"]),
        _step("step-2", "计算关联规则指标", "计算规则 牛奶→面包 的支持度、置信度和提升度。", "生成 support、confidence、lift。",
              TRANSACTIONS_CODE + "# TODO\n",
              TRANSACTIONS_CODE + "n = len(transactions)\nmilk = sum('牛奶' in basket for basket in transactions)\nbread = sum('面包' in basket for basket in transactions)\nboth = sum({'牛奶', '面包'}.issubset(basket) for basket in transactions)\nsupport = both / n\nconfidence = both / milk\nlift = confidence / (bread / n)\nprint(support, confidence, lift)\n",
              {"requiredCalls": ["len", "sum"], "requiredVariables": ["support", "confidence", "lift"],
               "expectedVariableNumeric": {"support": {"min": 0, "max": 1}, "confidence": {"min": 0, "max": 1}, "lift": {"min": 0}}},
              ["支持度", "置信度", "提升度"], 12),
    ],
    {"id": "association_challenge", "title": "挑战：筛选强关联规则",
     "description": "计算所有商品对的规则指标，把 confidence≥0.6 的规则保存到 strong_rules 列表。",
     "starterCode": "", "referenceAnswer": TRANSACTIONS_CODE + "items = sorted(set().union(*transactions))\nstrong_rules = []\nfor left in items:\n    left_count = sum(left in basket for basket in transactions)\n    for right in items:\n        if left == right:\n            continue\n        both = sum({left, right}.issubset(basket) for basket in transactions)\n        confidence = both / left_count\n        if confidence >= 0.6:\n            strong_rules.append({'rule': f'{left}->{right}', 'confidence': confidence})\nprint(strong_rules)\n",
     "evaluator": {"requiredVariables": ["strong_rules"], "variableTypes": {"strong_rules": "list"}}, "score": 20},
    difficulty="intermediate", minutes=35,
)


M14_ANOMALY = _lesson(
    "anomaly_detection_wine", "m14-anomaly-text-mining", "用 Isolation Forest 检测异常样本",
    "利用无监督异常检测识别偏离主体分布的样本，并分析异常比例。",
    [
        _step("step-1", "训练异常检测器", "训练 IsolationForest 并生成 anomaly_label。", "保存 anomaly_count。",
              "# TODO: 检测异常值\n",
              "import pandas as pd\nfrom sklearn.ensemble import IsolationForest\ndata = pd.read_csv('wine.csv')\nX = data.drop('target', axis=1)\ndetector = IsolationForest(contamination=0.05, random_state=42)\nanomaly_label = detector.fit_predict(X)\nanomaly_count = int((anomaly_label == -1).sum())\nprint('异常样本数:', anomaly_count)\n",
              {"requiredCalls": ["IsolationForest", "detector.fit_predict"],
               "requiredVariables": ["detector", "anomaly_label", "anomaly_count"],
               "expectedVariableNumeric": {"anomaly_count": {"min": 1, "max": 30}}}, ["IsolationForest", "contamination", "异常标签"]),
        _step("step-2", "提取异常样本", "把异常标签写回数据并提取 anomalies。", "生成 anomalies 和 anomaly_rate。",
              "# TODO: 提取异常样本\n",
              "import pandas as pd\nfrom sklearn.ensemble import IsolationForest\ndata = pd.read_csv('wine.csv')\nX = data.drop('target', axis=1)\ndata['anomaly'] = IsolationForest(contamination=0.05, random_state=42).fit_predict(X)\nanomalies = data[data['anomaly'] == -1]\nanomaly_rate = len(anomalies) / len(data)\nprint(anomalies.head())\nprint(anomaly_rate)\n",
              {"requiredVariables": ["anomalies", "anomaly_rate"], "variableTypes": {"anomalies": "DataFrame"},
               "expectedVariableNumeric": {"anomaly_rate": {"min": 0.01, "max": 0.2}}},
              ["异常样本", "异常比例", "结果解释"], 12),
    ],
    {"id": "anomaly_challenge", "title": "挑战：比较不同污染率",
     "description": "比较 contamination=0.03、0.05、0.1 时检测到的异常数量，保存 counts。",
     "starterCode": "", "referenceAnswer": "import pandas as pd\nfrom sklearn.ensemble import IsolationForest\ndata = pd.read_csv('wine.csv')\nX = data.drop('target', axis=1)\ncounts = []\nfor rate in [0.03, 0.05, 0.1]:\n    labels = IsolationForest(contamination=rate, random_state=42).fit_predict(X)\n    counts.append(int((labels == -1).sum()))\nprint(counts)\n",
     "evaluator": {"requiredVariables": ["counts"], "variableTypes": {"counts": "list"}}, "score": 20},
    difficulty="intermediate", minutes=30,
)


M14_TEXT = _lesson(
    "tfidf_text_mining", "m14-anomaly-text-mining", "TF-IDF 文本表示与相似度",
    "把中文短文本转换为 TF-IDF 特征，并用余弦相似度寻找相近文档。",
    [
        _step("step-1", "构建 TF-IDF 矩阵", "使用 TfidfVectorizer 把分词后的文本转换为稀疏矩阵。", "生成 tfidf 和 vocabulary_size。",
              "# TODO: 构建文本特征\n",
              "from sklearn.feature_extraction.text import TfidfVectorizer\ndocuments = ['数据 挖掘 发现 模式', '机器 学习 训练 模型', '数据 分析 可视化', '模型 评估 交叉 验证']\nvectorizer = TfidfVectorizer(tokenizer=str.split, token_pattern=None, lowercase=False)\ntfidf = vectorizer.fit_transform(documents)\nvocabulary_size = len(vectorizer.vocabulary_)\nprint(tfidf.shape, vocabulary_size)\n",
              {"requiredCalls": ["TfidfVectorizer", "vectorizer.fit_transform", "len"],
               "requiredVariables": ["documents", "tfidf", "vocabulary_size"],
               "expectedVariableNumeric": {"vocabulary_size": {"min": 8}}}, ["TF-IDF", "词表", "稀疏矩阵"]),
        _step("step-2", "计算文档相似度", "用余弦相似度计算文档两两相似关系。", "生成 similarity 和 most_similar。",
              "# TODO: 计算相似度\n",
              "import numpy as np\nfrom sklearn.feature_extraction.text import TfidfVectorizer\nfrom sklearn.metrics.pairwise import cosine_similarity\ndocuments = ['数据 挖掘 发现 模式', '机器 学习 训练 模型', '数据 分析 可视化', '模型 评估 交叉 验证']\ntfidf = TfidfVectorizer(tokenizer=str.split, token_pattern=None, lowercase=False).fit_transform(documents)\nsimilarity = cosine_similarity(tfidf)\nmost_similar = int(np.argsort(similarity[0])[-2])\nprint(similarity)\nprint('与文档0最相似:', most_similar)\n",
              {"requiredCalls": ["cosine_similarity", "np.argsort"], "requiredVariables": ["similarity", "most_similar"],
               "variableTypes": {"similarity": "ndarray"},
               "expectedVariableNumeric": {"most_similar": {"min": 1, "max": 3}}}, ["余弦相似度", "文本检索", "相似文档"], 12),
    ],
    {"id": "tfidf_challenge", "title": "挑战：提取每篇文档的关键词",
     "description": "从 TF-IDF 矩阵中提取每篇文档权重最高的词，保存到 top_terms。",
     "starterCode": "", "referenceAnswer": "import numpy as np\nfrom sklearn.feature_extraction.text import TfidfVectorizer\ndocuments = ['数据 挖掘 发现 模式', '机器 学习 训练 模型', '数据 分析 可视化', '模型 评估 交叉 验证']\nvectorizer = TfidfVectorizer(tokenizer=str.split, token_pattern=None, lowercase=False)\ntfidf = vectorizer.fit_transform(documents)\nterms = vectorizer.get_feature_names_out()\ntop_terms = [terms[int(np.argmax(row))] for row in tfidf.toarray()]\nprint(top_terms)\n",
     "evaluator": {"requiredVariables": ["top_terms"], "variableTypes": {"top_terms": "list"}}, "score": 20},
    difficulty="intermediate", minutes=30,
)


M15_CAPSTONE = _lesson(
    "capstone_titanic_pipeline", "m15-capstone", "泰坦尼克端到端综合项目",
    "把清洗、特征工程、模型比较和结果报告串成可复现的完整项目。",
    [
        _step("step-1", "建立可复现数据管道", "完成缺失处理、编码和训练测试划分。", "生成 X_train、X_test、y_train、y_test。",
              "# TODO: 准备项目数据\n",
              "import pandas as pd\nfrom sklearn.model_selection import train_test_split\ndata = pd.read_csv('titanic.csv')\ndata['Age'] = data['Age'].fillna(data['Age'].median())\ndata = pd.get_dummies(data, columns=['Sex'], drop_first=True, dtype=int)\nX, y = data.drop('survived', axis=1), data['survived']\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)\nprint(X_train.shape, X_test.shape)\n",
              {"requiredCalls": ["pd.read_csv", "pd.get_dummies", "train_test_split"],
               "requiredVariables": ["X_train", "X_test", "y_train", "y_test"]},
              ["数据管道", "可复现划分", "特征矩阵"]),
        _step("step-2", "比较模型并生成报告", "比较逻辑回归和随机森林，生成 project_report。", "保存 best_model、best_acc、project_report。",
              "# TODO: 比较模型\n",
              "import pandas as pd\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.metrics import accuracy_score\ndata = pd.read_csv('titanic.csv')\ndata['Age'] = data['Age'].fillna(data['Age'].median())\ndata = pd.get_dummies(data, columns=['Sex'], drop_first=True, dtype=int)\nX, y = data.drop('survived', axis=1), data['survived']\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)\nmodels = {'逻辑回归': LogisticRegression(max_iter=1000), '随机森林': RandomForestClassifier(n_estimators=100, random_state=42)}\nscores = {}\nfor name, model in models.items():\n    model.fit(X_train, y_train)\n    scores[name] = accuracy_score(y_test, model.predict(X_test))\nbest_model = max(scores, key=scores.get)\nbest_acc = float(scores[best_model])\nproject_report = {'best_model': best_model, 'accuracy': best_acc, 'test_samples': len(X_test)}\nprint(project_report)\n",
              {"requiredCalls": ["LogisticRegression", "RandomForestClassifier", "accuracy_score"],
               "requiredVariables": ["scores", "best_model", "best_acc", "project_report"],
               "expectedVariableNumeric": {"best_acc": {"min": 0.5}}},
              ["模型比较", "测试集", "项目报告"], 14),
    ],
    {"id": "capstone_challenge", "title": "挑战：完成可解释项目交付",
     "description": "训练随机森林，输出准确率和按重要性排序的 feature_importance，并形成 delivery 字典。",
     "starterCode": "", "referenceAnswer": "import pandas as pd\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.metrics import accuracy_score\ndata = pd.read_csv('titanic.csv')\ndata['Age'] = data['Age'].fillna(data['Age'].median())\ndata = pd.get_dummies(data, columns=['Sex'], drop_first=True, dtype=int)\nX, y = data.drop('survived', axis=1), data['survived']\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42, stratify=y)\nmodel = RandomForestClassifier(n_estimators=100, random_state=42).fit(X_train, y_train)\nacc = accuracy_score(y_test, model.predict(X_test))\nfeature_importance = dict(sorted(zip(X.columns, model.feature_importances_), key=lambda item: item[1], reverse=True))\ndelivery = {'accuracy': float(acc), 'feature_importance': feature_importance, 'limitation': '仅用于教学数据，不应用于真实生存决策'}\nprint(delivery)\n",
     "evaluator": {"requiredVariables": ["acc", "feature_importance", "delivery"],
                   "expectedVariableNumeric": {"acc": {"min": 0.5}}}, "score": 25},
    difficulty="advanced", minutes=45,
)


# ============================================================
# M02 新增：NumPy 数组运算
# ============================================================
M02_NUMPY = _lesson(
    "numpy_array_operations", "m02-python-foundations", "NumPy 数组运算与向量化操作",
    "掌握 NumPy 创建数组、切片索引、向量化运算和数学计算的核心技能。",
    [
        _step("step-1", "创建数组与基本属性", "创建一维和二维数组，查看 shape、dtype、ndim。",
              "生成 arr_1d、arr_2d、arr_shape、arr_dtype。",
              "import numpy as np\n# TODO: 创建数组\n",
              "import numpy as np\narr_1d = np.array([1, 2, 3, 4, 5])\narr_2d = np.array([[1, 2, 3], [4, 5, 6]])\narr_shape = arr_2d.shape\narr_dtype = str(arr_2d.dtype)\nprint(arr_1d, arr_2d)\nprint(arr_shape, arr_dtype)\n",
              {"requiredImports": ["numpy"], "requiredCalls": ["np.array"],
               "requiredVariables": ["arr_1d", "arr_2d", "arr_shape", "arr_dtype"]},
              ["ndarray", "shape", "dtype"]),
        _step("step-2", "切片索引与向量化运算", "对数组切片并执行向量化加减乘除。",
              "生成 sliced、added、result_mean。",
              "import numpy as np\narr = np.array([[10, 20, 30], [40, 50, 60], [70, 80, 90]])\n# TODO\n",
              "import numpy as np\narr = np.array([[10, 20, 30], [40, 50, 60], [70, 80, 90]])\nsliced = arr[0:2, 1:3]\nadded = arr + 5\nresult_mean = float(arr.mean())\nprint(sliced)\nprint(added)\nprint(result_mean)\n",
              {"requiredCalls": ["np.array"], "requiredVariables": ["sliced", "added", "result_mean"],
               "variableTypes": {"sliced": "ndarray"}, "expectedVariableNumeric": {"result_mean": {"min": 40, "max": 60}}},
              ["切片", "向量化", "均值"], 12),
    ],
    {"id": "numpy_challenge", "title": "挑战：用 NumPy 实现标准化",
     "description": "对数组 [2,4,6,8,10] 进行 Z-score 标准化（减均值除标准差），保存到 normalized。",
     "starterCode": "", "referenceAnswer": "import numpy as np\narr = np.array([2, 4, 6, 8, 10])\nnormalized = (arr - arr.mean()) / arr.std()\nprint(normalized)\n",
     "evaluator": {"requiredCalls": ["np.array"], "requiredVariables": ["normalized"],
                  "variableTypes": {"normalized": "ndarray"}}, "score": 20},
)

M02_PANDAS = _lesson(
    "pandas_dataframe_operations", "m02-python-foundations", "pandas DataFrame 核心操作",
    "构建 DataFrame、筛选数据、分组聚合与文件读写。",
    [
        _step("step-1", "构建 DataFrame 与查看信息", "用字典创建 DataFrame，查看 shape 和 describe。",
              "生成 df 和 stats。",
              "import pandas as pd\n# TODO: 创建和描述数据\n",
              "import pandas as pd\ndf = pd.DataFrame({'name': ['A', 'B', 'C', 'D', 'E'], 'score': [85, 92, 78, 88, 95], 'age': [20, 22, 21, 23, 20]})\ndf_shape = df.shape\nstats = df.describe()\nprint(df)\nprint(df_shape)\nprint(stats)\n",
              {"requiredCalls": ["pd.DataFrame", "df.describe"], "requiredVariables": ["df", "df_shape", "stats"],
               "variableTypes": {"df": "DataFrame", "stats": "DataFrame"}},
              ["DataFrame", "describe", "shape"]),
        _step("step-2", "数据筛选与分组聚合", "用布尔索引筛选数据，按分组做聚合。",
              "生成 high_scores 和 group_mean。",
              "import pandas as pd\ndf = pd.DataFrame({'name': ['A', 'B', 'C', 'D', 'E'], 'score': [85, 92, 78, 88, 95], 'age': [20, 22, 21, 23, 20]})\n# TODO\n",
              "import pandas as pd\ndf = pd.DataFrame({'name': ['A', 'B', 'C', 'D', 'E'], 'score': [85, 92, 78, 88, 95], 'age': [20, 22, 21, 23, 20]})\nhigh_scores = df[df['score'] > 85]\ngroup_mean = df.groupby('age')['score'].mean().reset_index()\nprint(high_scores)\nprint(group_mean)\n",
              {"requiredCalls": ["pd.DataFrame", "df.groupby"], "requiredVariables": ["high_scores", "group_mean"],
               "variableTypes": {"high_scores": "DataFrame", "group_mean": "DataFrame"}},
              ["布尔索引", "groupby", "聚合"], 12),
    ],
    {"id": "pandas_challenge", "title": "挑战：加载 CSV 并完成分析",
     "description": "读取 iris.csv，筛选 sepal_length > 5.0 的样本，按 species 分组计算各特征均值。",
     "starterCode": "", "referenceAnswer": "import pandas as pd\ndata = pd.read_csv('iris.csv')\nfiltered = data[data['sepal_length'] > 5.0]\nspecies_mean = data.groupby('species').mean(numeric_only=True)\nprint(len(filtered))\nprint(species_mean)\n",
     "evaluator": {"requiredCalls": ["pd.read_csv", "data.groupby"], "requiredVariables": ["filtered", "species_mean"],
                  "variableTypes": {"filtered": "DataFrame", "species_mean": "DataFrame"}}, "score": 20},
    difficulty="beginner", minutes=35,
)


# ============================================================
# M02 L6：筛选、排序与索引
# ============================================================
M02_FILTER_SORT = _lesson(
    "filter_sort_index", "m02-python-foundations", "筛选、排序与索引",
    "掌握布尔索引、query、isin 多条件筛选，sort_values 排序以及 loc/iloc 行列定位。",
    [
        _step("step-1", "多条件筛选", "用布尔索引、query 和 isin 筛选目标行。",
              "生成 mask_df、query_df、isin_df。",
              "import pandas as pd\ndf = pd.DataFrame({'name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'], 'age': [25, 32, 28, 35, 22], 'score': [88, 92, 78, 85, 95], 'city': ['NY', 'LA', 'NY', 'SF', 'LA']})\n# TODO\n",
              "import pandas as pd\ndf = pd.DataFrame({'name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'], 'age': [25, 32, 28, 35, 22], 'score': [88, 92, 78, 85, 95], 'city': ['NY', 'LA', 'NY', 'SF', 'LA']})\nmask_df = df[(df['age'] > 25) & (df['score'] > 80)]\nquery_df = df.query('age > 25 and score > 80')\nisin_df = df[df['city'].isin(['NY', 'SF'])]\nprint('mask_df:')\nprint(mask_df)\nprint('isin_df:')\nprint(isin_df)\n",
              {"requiredCalls": ["pd.DataFrame", "df.query", "df['city'].isin"],
               "requiredVariables": ["mask_df", "query_df", "isin_df"],
               "variableTypes": {"mask_df": "DataFrame", "isin_df": "DataFrame"}},
              ["布尔索引", "query", "isin"]),
        _step("step-2", "排序与行列索引", "用 sort_values 排序，使用 loc 和 iloc 定位。",
              "生成 sorted_df、loc_result、iloc_result。",
              "import pandas as pd\ndf = pd.DataFrame({'name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'], 'age': [25, 32, 28, 35, 22], 'score': [88, 92, 78, 85, 95]})\n# TODO\n",
              "import pandas as pd\ndf = pd.DataFrame({'name': ['Alice', 'Bob', 'Charlie', 'David', 'Eve'], 'age': [25, 32, 28, 35, 22], 'score': [88, 92, 78, 85, 95]})\nsorted_df = df.sort_values('score', ascending=False)\nloc_result = df.loc[df['age'] > 25, ['name', 'score']]\niloc_result = df.iloc[0:3, 1:3]\nprint('按分数降序:')\nprint(sorted_df)\nprint('loc 结果:')\nprint(loc_result)\nprint('iloc 结果:')\nprint(iloc_result)\n",
              {"requiredCalls": ["pd.DataFrame", "df.sort_values", "df.loc", "df.iloc"],
               "requiredVariables": ["sorted_df", "loc_result", "iloc_result"],
               "variableTypes": {"sorted_df": "DataFrame"}},
              ["sort_values", "loc", "iloc"], 12),
    ],
    {"id": "filter_sort_challenge", "title": "挑战：综合筛选排序分析",
     "description": "加载 iris.csv，筛选 sepal_length > 5.0 且 petal_width < 2.0 的样本，按 petal_length 降序排。",
     "starterCode": "", "referenceAnswer": "import pandas as pd\ndata = pd.read_csv('iris.csv')\nfiltered = data[(data['sepal_length'] > 5.0) & (data['petal_width'] < 2.0)]\nresult = filtered.sort_values('petal_length', ascending=False)\nprint('筛选结果数量:', len(result))\nprint(result.head())\n",
     "evaluator": {"requiredCalls": ["pd.read_csv", "sort_values"],
                  "requiredVariables": ["filtered", "result"],
                  "variableTypes": {"result": "DataFrame"}}, "score": 20},
    difficulty="beginner", minutes=30,
)


# ============================================================
# M02 L7：分组、聚合与透视
# ============================================================
M02_GROUP_PIVOT = _lesson(
    "groupby_pivot_table", "m02-python-foundations", "分组、聚合与透视",
    "掌握 groupby 分组统计、agg 多函数聚合并用 pivot_table 创建透视表。",
    [
        _step("step-1", "分组与聚合", "对销售数据按地区和产品分组，执行多聚合函数。",
              "生成 group_df、agg_df。",
              "import pandas as pd\nsales = pd.DataFrame({'region': ['East', 'East', 'West', 'West', 'North'], 'product': ['A', 'B', 'A', 'B', 'A'], 'amount': [100, 150, 200, 120, 180], 'quantity': [10, 15, 20, 12, 18]})\n# TODO\n",
              "import pandas as pd\nsales = pd.DataFrame({'region': ['East', 'East', 'West', 'West', 'North'], 'product': ['A', 'B', 'A', 'B', 'A'], 'amount': [100, 150, 200, 120, 180], 'quantity': [10, 15, 20, 12, 18]})\ngroup_df = sales.groupby('region')['amount'].sum().reset_index()\nagg_df = sales.groupby('product').agg({'amount': ['sum', 'mean', 'count'], 'quantity': 'sum'}).reset_index()\nprint('按地区汇总:')\nprint(group_df)\nprint('按产品多聚合:')\nprint(agg_df)\n",
              {"requiredCalls": ["pd.DataFrame", "sales.groupby", "agg"],
               "requiredVariables": ["group_df", "agg_df"],
               "variableTypes": {"group_df": "DataFrame", "agg_df": "DataFrame"}},
              ["groupby", "agg", "聚合函数"]),
        _step("step-2", "数据透视表", "使用 pivot_table 创建透视表。",
              "生成 pivot、pivot_multi。",
              "import pandas as pd\nsales = pd.DataFrame({'region': ['East', 'East', 'West', 'West', 'North'], 'product': ['A', 'B', 'A', 'A', 'B'], 'quarter': ['Q1', 'Q1', 'Q1', 'Q2', 'Q2'], 'amount': [100, 150, 200, 120, 180]})\n# TODO\n",
              "import pandas as pd\nsales = pd.DataFrame({'region': ['East', 'East', 'West', 'West', 'North'], 'product': ['A', 'B', 'A', 'A', 'B'], 'quarter': ['Q1', 'Q1', 'Q1', 'Q2', 'Q2'], 'amount': [100, 150, 200, 120, 180]})\npivot = pd.pivot_table(sales, values='amount', index='region', columns='product', aggfunc='sum', fill_value=0)\npivot_multi = pd.pivot_table(sales, values='amount', index='region', columns=['product', 'quarter'], aggfunc='sum', fill_value=0)\nprint('按地区x产品透视:')\nprint(pivot)\nprint('多级透视:')\nprint(pivot_multi)\n",
              {"requiredCalls": ["pd.pivot_table"],
               "requiredVariables": ["pivot", "pivot_multi"],
               "variableTypes": {"pivot": "DataFrame", "pivot_multi": "DataFrame"}},
              ["pivot_table", "透视表", "fill_value"], 12),
    ],
    {"id": "group_pivot_challenge", "title": "挑战：完整分组分析",
     "description": "读取 iris.csv，按 species 分组计算各特征的均值和中位数。",
     "starterCode": "", "referenceAnswer": "import pandas as pd\ndata = pd.read_csv('iris.csv')\nmeans = data.groupby('species').mean(numeric_only=True)\nmedians = data.groupby('species').median(numeric_only=True)\nprint('均值:')\nprint(means)\nprint('中位数:')\nprint(medians)\n",
     "evaluator": {"requiredCalls": ["pd.read_csv", "data.groupby"],
                  "requiredVariables": ["means", "medians"],
                  "variableTypes": {"means": "DataFrame", "medians": "DataFrame"}}, "score": 20},
    difficulty="beginner", minutes=30,
)

# ============================================================
# M04 新增：EDA 可视化
# ============================================================
M04_EDA_VIZ = _lesson(
    "eda_visualization_iris", "m04-eda-visualization", "探索性数据分析：从单变量到多变量",
    "对鸢尾花数据执行完整的 EDA：直方图、箱线图、散点图和相关矩阵热力图。",
    [
        _step("step-1", "数据质量检查与单变量分析", "统计缺失值、重复值，绘制直方图。",
              "生成 missing_count、dup_count。",
              "import pandas as pd\nimport matplotlib.pyplot as plt\ndata = pd.read_csv('iris.csv')\n# TODO\n",
              "import pandas as pd\nimport matplotlib.pyplot as plt\ndata = pd.read_csv('iris.csv')\nmissing_count = int(data.isna().sum().sum())\ndup_count = int(data.duplicated().sum())\nplt.figure(figsize=(10, 6))\nfor i, col in enumerate(data.select_dtypes(include='number').columns, 1):\n    plt.subplot(2, 2, i)\n    plt.hist(data[col], bins=15, edgecolor='black', alpha=0.7)\n    plt.title(col)\nplt.tight_layout()\nprint('缺失值:', missing_count, '重复值:', dup_count)\n",
              {"requiredCalls": ["pd.read_csv", "data.isna", "data.duplicated", "plt.hist", "plt.subplot"],
               "requiredVariables": ["missing_count", "dup_count"],
               "expectedVariableNumeric": {"missing_count": {"min": 0, "max": 150}}},
              ["缺失值", "重复值", "直方图"]),
        _step("step-2", "箱线图与散点图", "按类别绘制箱线图，绘制两个特征的散点图并计算 Pearson 相关系数。",
              "生成 corr_value。",
              "import pandas as pd\nimport matplotlib.pyplot as plt\ndata = pd.read_csv('iris.csv')\n# TODO\n",
              "import pandas as pd\nimport matplotlib.pyplot as plt\ndata = pd.read_csv('iris.csv')\nplt.figure(figsize=(10, 5))\nplt.subplot(1, 2, 1)\ndata.boxplot(column='sepal_length', by='species')\nplt.title('Sepal Length by Species')\nplt.subplot(1, 2, 2)\ncorr_value = float(data['sepal_length'].corr(data['petal_length']))\nfor species, group in data.groupby('species'):\n    plt.scatter(group['sepal_length'], group['petal_length'], label=species, alpha=0.6)\nplt.xlabel('Sepal Length')\nplt.ylabel('Petal Length')\nplt.legend()\nplt.tight_layout()\nprint('Pearson r:', corr_value)\n",
              {"requiredCalls": ["plt.subplot", "data.boxplot", "plt.scatter", "data['sepal_length'].corr"],
               "requiredVariables": ["corr_value"],
               "expectedVariableNumeric": {"corr_value": {"min": 0.7, "max": 1.01}}},
              ["箱线图", "散点图", "Pearson相关系数"], 12),
    ],
    {"id": "eda_viz_challenge", "title": "挑战：绘制相关矩阵热力图",
     "description": "计算数值列的相关系数矩阵，用 seaborn heatmap 绘制热力图。",
     "starterCode": "", "referenceAnswer": "import pandas as pd\nimport matplotlib.pyplot as plt\nimport seaborn as sns\ndata = pd.read_csv('iris.csv')\nnumeric_data = data.select_dtypes(include='number')\ncorr_matrix = numeric_data.corr()\nplt.figure(figsize=(8, 6))\nsns.heatmap(corr_matrix, annot=True, cmap='coolwarm', fmt='.2f')\nplt.title('Correlation Heatmap')\nplt.tight_layout()\nprint(corr_matrix)\n",
     "evaluator": {"requiredCalls": ["pd.read_csv", "numeric_data.corr", "sns.heatmap"],
                  "requiredVariables": ["corr_matrix"]}, "score": 20},
    difficulty="beginner", minutes=35,
)

M04_ADVANCED_EDA = _lesson(
    "advanced_eda_pairplot", "m04-eda-visualization", "高维可视化：Pairplot 与自动化报告",
    "使用 pairplot 展示特征两两关系，用 parallel_coordinates 探索高维模式。",
    [
        _step("step-1", "Pairplot 配对图", "用 seaborn pairplot 展示特征两两关系。",
              "生成 pairplot 图。",
              "import pandas as pd\nimport matplotlib.pyplot as plt\nimport seaborn as sns\ndata = pd.read_csv('iris.csv')\n# TODO\n",
              "import pandas as pd\nimport matplotlib.pyplot as plt\nimport seaborn as sns\ndata = pd.read_csv('iris.csv')\nsns.pairplot(data, hue='species', diag_kind='hist')\nplt.tight_layout()\n",
              {"requiredCalls": ["pd.read_csv", "sns.pairplot"]},
              ["pairplot", "分类着色", "对角直方图"]),
        _step("step-2", "偏度与峰度分析", "计算各数值列的偏度和峰度，用条形图对比。",
              "生成 skew_vals、kurt_vals。",
              "import pandas as pd\nimport matplotlib.pyplot as plt\ndata = pd.read_csv('iris.csv')\n# TODO\n",
              "import pandas as pd\nimport matplotlib.pyplot as plt\ndata = pd.read_csv('iris.csv')\nnumeric_cols = data.select_dtypes(include='number').columns\nskew_vals = data[numeric_cols].skew()\nkurt_vals = data[numeric_cols].kurtosis()\nplt.figure(figsize=(10, 4))\nplt.subplot(1, 2, 1)\nplt.bar(numeric_cols, skew_vals)\nplt.title('Skewness')\nplt.xticks(rotation=45)\nplt.subplot(1, 2, 2)\nplt.bar(numeric_cols, kurt_vals)\nplt.title('Kurtosis')\nplt.xticks(rotation=45)\nplt.tight_layout()\nprint(skew_vals)\nprint(kurt_vals)\n",
              {"requiredCalls": ["pd.read_csv", "data.select_dtypes", "plt.bar"],
               "requiredVariables": ["skew_vals", "kurt_vals"]},
              ["偏度", "峰度", "分布形态"], 12),
    ],
    {"id": "advanced_eda_challenge", "title": "挑战：绘制误导图表并修正",
     "description": "画两张同样的数据柱状图：一张纵轴从 0 开始，另一张截断到 [3, 5]，展示视觉误导。",
     "starterCode": "", "referenceAnswer": "import pandas as pd\nimport matplotlib.pyplot as plt\ndata = pd.read_csv('iris.csv')\nmeans = data.groupby('species')['sepal_length'].mean()\nfig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12, 4))\nax1.bar(means.index, means.values)\nax1.set_ylim(0, 8)\nax1.set_title('Axis from 0 (Correct)')\nax2.bar(means.index, means.values)\nax2.set_ylim(3, 5)\nax2.set_title('Truncated Axis (Misleading!)')\nplt.tight_layout()\n",
     "evaluator": {"requiredCalls": ["plt.subplots", "ax1.bar", "ax2.bar"]}, "score": 20},
    difficulty="intermediate", minutes=35,
)


# ============================================================
# M05 新增：特征工程
# ============================================================
M05_SCALING_ENCODING = _lesson(
    "scaling_encoding_feature_eng", "m05-data-preprocessing", "标准化编码与 PCA 降维",
    "对比 MinMax/Z-score/Robust 三种缩放，掌握 PCA 降维和方差贡献率分析。",
    [
        _step("step-1", "三种标准化对比", "对 wine 数据分别做 MinMax、Standard、Robust 缩放。",
              "生成 scaler_names、scaler_means。",
              "import pandas as pd\nfrom sklearn.preprocessing import MinMaxScaler, StandardScaler, RobustScaler\ndata = pd.read_csv('wine.csv')\nX = data.drop('target', axis=1)\n# TODO\n",
              "import pandas as pd\nfrom sklearn.preprocessing import MinMaxScaler, StandardScaler, RobustScaler\ndata = pd.read_csv('wine.csv')\nX = data.drop('target', axis=1)\nscalers = {'MinMax': MinMaxScaler(), 'Standard': StandardScaler(), 'Robust': RobustScaler()}\nscaler_names = list(scalers.keys())\nscaler_means = {}\nfor name, scaler in scalers.items():\n    scaled = scaler.fit_transform(X)\n    scaler_means[name] = float(scaled.mean())\nprint(scaler_means)\n",
              {"requiredCalls": ["MinMaxScaler", "StandardScaler", "RobustScaler"],
               "requiredVariables": ["scaler_names", "scaler_means"]},
              ["MinMax", "Z-score", "RobustScaler"]),
        _step("step-2", "PCA 降维", "对 wine 数据做 PCA 降维到 2 维，输出方差贡献率。",
              "生成 X_pca、explained_ratio。",
              "import pandas as pd\nfrom sklearn.preprocessing import StandardScaler\nfrom sklearn.decomposition import PCA\ndata = pd.read_csv('wine.csv')\nX = data.drop('target', axis=1)\n# TODO\n",
              "import pandas as pd\nfrom sklearn.preprocessing import StandardScaler\nfrom sklearn.decomposition import PCA\ndata = pd.read_csv('wine.csv')\nX = data.drop('target', axis=1)\nX_scaled = StandardScaler().fit_transform(X)\npca = PCA(n_components=2)\nX_pca = pca.fit_transform(X_scaled)\nexplained_ratio = pca.explained_variance_ratio_\nprint('PCA 方差贡献率:', explained_ratio)\nprint('累积:', sum(explained_ratio))\n",
              {"requiredCalls": ["StandardScaler", "PCA", "pca.fit_transform", "pca.explained_variance_ratio_"],
               "requiredVariables": ["X_pca", "explained_ratio"],
               "variableTypes": {"X_pca": "ndarray"}},
              ["PCA", "方差贡献率", "降维"], 12),
    ],
    {"id": "scaling_encoding_challenge", "title": "挑战：Pipeline 流水线与类别不平衡",
     "description": "构建 StandardScaler+PCA+LogisticRegression 的 Pipeline，输出准确率 acc 和 pipeline。",
     "starterCode": "", "referenceAnswer": "import pandas as pd\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.pipeline import Pipeline\nfrom sklearn.preprocessing import StandardScaler\nfrom sklearn.decomposition import PCA\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import accuracy_score\ndata = pd.read_csv('iris.csv')\nX, y = data.drop('species', axis=1), data['species']\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\npipeline = Pipeline([('scaler', StandardScaler()), ('pca', PCA(n_components=2)), ('clf', LogisticRegression(max_iter=1000))])\npipeline.fit(X_train, y_train)\nacc = float(accuracy_score(y_test, pipeline.predict(X_test)))\nprint('Pipeline 准确率:', acc)\n",
     "evaluator": {"requiredCalls": ["Pipeline", "StandardScaler", "PCA", "accuracy_score"],
                  "requiredVariables": ["pipeline", "acc"],
                  "expectedVariableNumeric": {"acc": {"min": 0.7}}}, "score": 25},
    difficulty="intermediate", minutes=35,
)


# ============================================================
# M05 L6：去重与异常数据检测
# ============================================================
M05_OUTLIER_DEDUP = _lesson(
    "outlier_detection_dedup", "m05-data-preprocessing", "去重与异常数据检测",
    "用 drop_duplicates 去重，Z-score 和 IQR 方法实现异常检测代码。",
    [
        _step("step-1", "去重与数据一致性", "检测并删除重复行，统计去重前后行数。",
              "生成 before_rows、after_rows、dup_count。",
              "import pandas as pd\nimport numpy as np\ndata = pd.DataFrame({'id': [1, 2, 2, 3, 4, 4, 4], 'value': [10, 20, 20, 30, 40, 40, 40], 'category': ['A', 'B', 'B', 'A', 'C', 'C', 'C']})\n# TODO\n",
              "import pandas as pd\nimport numpy as np\ndata = pd.DataFrame({'id': [1, 2, 2, 3, 4, 4, 4], 'value': [10, 20, 20, 30, 40, 40, 40], 'category': ['A', 'B', 'B', 'A', 'C', 'C', 'C']})\nbefore_rows = len(data)\ndup_count = int(data.duplicated().sum())\ndata_clean = data.drop_duplicates()\nafter_rows = len(data_clean)\nprint(f'去重前:{before_rows} 重复行:{dup_count} 去重后:{after_rows}')\n",
              {"requiredCalls": ["pd.DataFrame", "data.duplicated", "data.drop_duplicates"],
               "requiredVariables": ["before_rows", "after_rows", "dup_count"],
               "expectedVariableNumeric": {"dup_count": {"min": 1, "max": 10}}},
              ["去重", "duplicated", "drop_duplicates"]),
        _step("step-2", "Z-score 与 IQR 异常检测", "对数值列实施 Z-score 和 IQR 异常标记。",
              "生成 z_flags、iqr_flags、z_count、iqr_count。",
              "import pandas as pd\nimport numpy as np\nnp.random.seed(42)\ndata = pd.DataFrame({'value': list(np.random.normal(50, 10, 100)) + [120, 5, 130]})\n# TODO\n",
              "import pandas as pd\nimport numpy as np\nnp.random.seed(42)\ndata = pd.DataFrame({'value': list(np.random.normal(50, 10, 100)) + [120, 5, 130]})\nz_scores = (data['value'] - data['value'].mean()) / data['value'].std()\nz_flags = np.abs(z_scores) > 3\nz_count = int(z_flags.sum())\nq1 = data['value'].quantile(0.25)\nq3 = data['value'].quantile(0.75)\niqr = q3 - q1\nlower, upper = q1 - 1.5 * iqr, q3 + 1.5 * iqr\niqr_flags = (data['value'] < lower) | (data['value'] > upper)\niqr_count = int(iqr_flags.sum())\nprint(f'Z-score 异常数:{z_count} IQR 异常数:{iqr_count}')\n",
              {"requiredCalls": ["pd.DataFrame", "data['value'].mean", "data['value'].quantile", "np.abs"],
               "requiredVariables": ["z_flags", "iqr_flags", "z_count", "iqr_count"],
               "expectedVariableNumeric": {"z_count": {"min": 0, "max": 10}, "iqr_count": {"min": 0, "max": 10}}},
              ["Z-score", "IQR", "异常检测"], 12),
    ],
    {"id": "outlier_dedup_challenge", "title": "挑战：全流程数据清洗",
     "description": "对 wine 数据执行：去重、分别用 Z-score 和 IQR 检测 alcohol 列异常，统计结果。",
     "starterCode": "", "referenceAnswer": "import pandas as pd\nimport numpy as np\ndata = pd.read_csv('wine.csv')\nbefore = len(data)\ndata = data.drop_duplicates()\nafter = len(data)\nalcohol = data['alcohol']\nz = np.abs((alcohol - alcohol.mean()) / alcohol.std()) > 3\niqr_q1, iqr_q3 = alcohol.quantile(0.25), alcohol.quantile(0.75)\niqr_width = iqr_q3 - iqr_q1\niqr_out = (alcohol < iqr_q1 - 1.5 * iqr_width) | (alcohol > iqr_q3 + 1.5 * iqr_width)\nz_count = int(z.sum())\niqr_count = int(iqr_out.sum())\nprint(f'去重:{before}->{after} Z异常:{z_count} IQR异常:{iqr_count}')\n",
     "evaluator": {"requiredCalls": ["pd.read_csv", "data.drop_duplicates", "np.abs"],
                  "requiredVariables": ["z_count", "iqr_count"]}, "score": 25},
    difficulty="intermediate", minutes=35,
)

# ============================================================
# M07 新增：ROC 与超参数搜索
# ============================================================
M07_ROC_GRIDSEARCH = _lesson(
    "roc_gridsearch_model_eval", "m07-modeling-evaluation", "ROC 曲线与超参数搜索",
    "绘制 ROC 曲线计算 AUC，使用 GridSearchCV 和学习曲线诊断模型。",
    [
        _step("step-1", "ROC 曲线与 AUC", "训练逻辑回归，绘制 ROC 曲线并计算 AUC。",
              "生成 fpr、tpr、roc_auc。",
              "# TODO: 绘制 ROC 曲线\n",
              "import pandas as pd\nimport matplotlib.pyplot as plt\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.metrics import roc_curve, auc\ndata = pd.read_csv('iris.csv')\ndata_binary = data[data['species'] != 'setosa'].copy()\ndata_binary['label'] = (data_binary['species'] == 'versicolor').astype(int)\nX = data_binary.drop(['species', 'label'], axis=1)\ny = data_binary['label']\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.3, random_state=42)\nmodel = LogisticRegression(max_iter=1000).fit(X_train, y_train)\ny_prob = model.predict_proba(X_test)[:, 1]\nfpr, tpr, _ = roc_curve(y_test, y_prob)\nroc_auc = float(auc(fpr, tpr))\nplt.figure()\nplt.plot(fpr, tpr, label=f'ROC (AUC={roc_auc:.3f})')\nplt.plot([0, 1], [0, 1], 'k--')\nplt.xlabel('FPR')\nplt.ylabel('TPR')\nplt.legend()\nplt.tight_layout()\nprint('AUC:', roc_auc)\n",
              {"requiredCalls": ["roc_curve", "auc", "model.predict_proba", "plt.plot"],
               "requiredVariables": ["fpr", "tpr", "roc_auc"],
               "expectedVariableNumeric": {"roc_auc": {"min": 0.5, "max": 1.01}}},
              ["ROC曲线", "AUC", "predict_proba"]),
        _step("step-2", "GridSearchCV 超参数搜索", "对决策树做 max_depth 和 criterion 的网格搜索。",
              "生成 best_params、best_score。",
              "# TODO: 完成网格搜索\n",
              "import pandas as pd\nfrom sklearn.model_selection import GridSearchCV, train_test_split\nfrom sklearn.tree import DecisionTreeClassifier\ndata = pd.read_csv('iris.csv')\nX, y = data.drop('species', axis=1), data['species']\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\nparam_grid = {'max_depth': [2, 3, 5, 7], 'criterion': ['gini', 'entropy']}\ngrid = GridSearchCV(DecisionTreeClassifier(random_state=42), param_grid, cv=5, scoring='accuracy')\ngrid.fit(X_train, y_train)\nbest_params = dict(grid.best_params_)\nbest_score = float(grid.best_score_)\nprint('最佳参数:', best_params)\nprint('最佳 CV 分数:', best_score)\n",
              {"requiredCalls": ["GridSearchCV", "grid.fit", "grid.best_params_", "grid.best_score_"],
               "requiredVariables": ["best_params", "best_score"],
               "expectedVariableNumeric": {"best_score": {"min": 0.7, "max": 1.01}}},
              ["GridSearchCV", "超参数", "网格搜索"], 12),
    ],
    {"id": "roc_gridsearch_challenge", "title": "挑战：绘制学习曲线",
     "description": "对不同训练集大小画出训练和验证分数，保存 train_sizes 和 train/test 分数。",
     "starterCode": "", "referenceAnswer": "import pandas as pd\nfrom sklearn.model_selection import learning_curve\nfrom sklearn.tree import DecisionTreeClassifier\nimport numpy as np\ndata = pd.read_csv('iris.csv')\nX, y = data.drop('species', axis=1), data['species']\ntrain_sizes, train_scores, test_scores = learning_curve(DecisionTreeClassifier(max_depth=5, random_state=42), X, y, cv=5, train_sizes=np.linspace(0.1, 1.0, 10))\ntrain_mean = train_scores.mean(axis=1)\ntest_mean = test_scores.mean(axis=1)\nprint('训练集大小:', [int(s) for s in train_sizes])\nprint('训练分数:', train_mean.round(3))\nprint('测试分数:', test_mean.round(3))\n",
     "evaluator": {"requiredCalls": ["learning_curve"],
                  "requiredVariables": ["train_sizes", "train_scores", "test_scores"]}, "score": 25},
    difficulty="intermediate", minutes=40,
)


# ============================================================
# M08 新增：决策树分裂原理与剪枝
# ============================================================
M08_DECISION_TREE = _lesson(
    "decision_tree_entropy_gini", "m08-decision-tree", "决策树分裂：信息熵与基尼系数",
    "手动计算信息熵、信息增益和基尼不纯度，理解节点分裂的数学原理。",
    [
        _step("step-1", "手动计算信息熵与增益", "给定二分类数据，计算信息熵和信息增益。",
              "生成 entropy、gain。",
              "import numpy as np\np_pos = 10 / 20\np_neg = 10 / 20\n# TODO: 计算熵\n",
              "import numpy as np\np_pos = 10 / 20\np_neg = 10 / 20\nentropy = -p_pos * np.log2(p_pos) - p_neg * np.log2(p_neg)\nleft_pos, left_neg = 8/10, 2/10\nright_pos, right_neg = 2/10, 8/10\nleft_entropy = -left_pos * np.log2(left_pos) - left_neg * np.log2(left_neg)\nright_entropy = -right_pos * np.log2(right_pos) - right_neg * np.log2(right_neg)\ngain = entropy - (10/20 * left_entropy + 10/20 * right_entropy)\nprint('初始熵:', entropy)\nprint('信息增益:', gain)\n",
              {"requiredCalls": ["np.log2"], "requiredVariables": ["entropy", "gain"],
               "expectedVariableNumeric": {"entropy": {"min": 0.9, "max": 1.1}, "gain": {"min": 0.1, "max": 0.5}}},
              ["信息熵", "信息增益", "log2"]),
        _step("step-2", "手动计算基尼不纯度", "计算分裂前后的基尼不纯度。",
              "生成 gini_before、gini_after。",
              "import numpy as np\n# TODO: 计算基尼不纯度\n",
              "import numpy as np\np1, p2 = 10/20, 10/20\ngini_before = 1 - (p1**2 + p2**2)\nleft_gini = 1 - ((8/10)**2 + (2/10)**2)\nright_gini = 1 - ((2/10)**2 + (8/10)**2)\ngini_after = 10/20 * left_gini + 10/20 * right_gini\nprint('分裂前基尼:', gini_before)\nprint('分裂后基尼:', gini_after)\n",
              {"requiredCalls": [], "requiredVariables": ["gini_before", "gini_after"],
               "expectedVariableNumeric": {"gini_before": {"min": 0.4, "max": 0.6}, "gini_after": {"min": 0.1, "max": 0.4}}},
              ["基尼不纯度", "纯度提升", "分裂指标"], 12),
    ],
    {"id": "dt_entropy_challenge", "title": "挑战：三种决策树对比",
     "description": "对 iris 数据分别用 gini 和 entropy 准则训练决策树，对比准确率。",
     "starterCode": "", "referenceAnswer": "import pandas as pd\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.metrics import accuracy_score\ndata = pd.read_csv('iris.csv')\nX, y = data.drop('species', axis=1), data['species']\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)\ngini_model = DecisionTreeClassifier(criterion='gini', max_depth=3, random_state=42).fit(X_train, y_train)\nentropy_model = DecisionTreeClassifier(criterion='entropy', max_depth=3, random_state=42).fit(X_train, y_train)\ngini_acc = float(accuracy_score(y_test, gini_model.predict(X_test)))\nentropy_acc = float(accuracy_score(y_test, entropy_model.predict(X_test)))\nscores = {'gini': gini_acc, 'entropy': entropy_acc}\nprint(scores)\n",
     "evaluator": {"requiredCalls": ["DecisionTreeClassifier", "accuracy_score"],
                  "requiredVariables": ["gini_acc", "entropy_acc", "scores"],
                  "expectedVariableNumeric": {"gini_acc": {"min": 0.7}}}, "score": 25},
)

M08_DT_PRUNE = _lesson(
    "decision_tree_prune_compare", "m08-decision-tree", "预剪枝与后剪枝实战",
    "通过 max_depth 预剪枝和 CART 代价复杂度后剪枝，观察树复杂度与泛化关系。",
    [
        _step("step-1", "预剪枝参数对比", "对比 max_depth=2/5/10/None 四种情况。",
              "生成 depths、train_scores、test_scores。",
              "import pandas as pd\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.metrics import accuracy_score\n# TODO\n",
              "import pandas as pd\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.metrics import accuracy_score\ndata = pd.read_csv('iris.csv')\nX, y = data.drop('species', axis=1), data['species']\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)\ndepths = [2, 5, 10, None]\ntrain_scores = []\ntest_scores = []\nfor d in depths:\n    dt = DecisionTreeClassifier(max_depth=d, random_state=42).fit(X_train, y_train)\n    train_scores.append(float(accuracy_score(y_train, dt.predict(X_train))))\n    test_scores.append(float(accuracy_score(y_test, dt.predict(X_test))))\nprint('深度:', depths)\nprint('训练集:', train_scores)\nprint('测试集:', test_scores)\n",
              {"requiredCalls": ["DecisionTreeClassifier", "accuracy_score"],
               "requiredVariables": ["depths", "train_scores", "test_scores"]},
              ["预剪枝", "max_depth", "过拟合"]),
        _step("step-2", "代价复杂度后剪枝", "用 cost_complexity_pruning_path 选择最佳 ccp_alpha。",
              "生成 best_alpha、pruned_acc。",
              "# TODO: CART 后剪枝\n",
              "import pandas as pd\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.metrics import accuracy_score\ndata = pd.read_csv('iris.csv')\nX, y = data.drop('species', axis=1), data['species']\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)\ndt_full = DecisionTreeClassifier(random_state=42).fit(X_train, y_train)\npath = dt_full.cost_complexity_pruning_path(X_train, y_train)\nbest_alpha = float(path.ccp_alphas[1]) if len(path.ccp_alphas) > 1 else 0.0\ndt_pruned = DecisionTreeClassifier(random_state=42, ccp_alpha=best_alpha).fit(X_train, y_train)\npruned_acc = float(accuracy_score(y_test, dt_pruned.predict(X_test)))\nprint('最优 alpha:', best_alpha)\nprint('剪枝后准确率:', pruned_acc)\n",
              {"requiredCalls": ["cost_complexity_pruning_path", "DecisionTreeClassifier"],
               "requiredVariables": ["best_alpha", "pruned_acc"],
               "expectedVariableNumeric": {"pruned_acc": {"min": 0.7, "max": 1.01}}},
              ["ccp_alpha", "后剪枝", "泛化"], 12),
    ],
    {"id": "dt_prune_challenge", "title": "挑战：绘制决策边界对比",
     "description": "用 iris 前两个特征，绘制 max_depth=1/3/None 三种树的决策边界。",
     "starterCode": "", "referenceAnswer": "import pandas as pd\nimport matplotlib.pyplot as plt\nimport numpy as np\nfrom sklearn.tree import DecisionTreeClassifier\ndata = pd.read_csv('iris.csv')\nX = data[['sepal_length', 'sepal_width']].values\ny = data['species'].astype('category').cat.codes\nfig, axes = plt.subplots(1, 3, figsize=(15, 4))\nfor i, depth in enumerate([1, 3, None]):\n    dt = DecisionTreeClassifier(max_depth=depth, random_state=42).fit(X, y)\n    x_min, x_max = X[:, 0].min()-0.5, X[:, 0].max()+0.5\n    y_min, y_max = X[:, 1].min()-0.5, X[:, 1].max()+0.5\n    xx, yy = np.meshgrid(np.arange(x_min, x_max, 0.02), np.arange(y_min, y_max, 0.02))\n    Z = dt.predict(np.c_[xx.ravel(), yy.ravel()]).reshape(xx.shape)\n    axes[i].contourf(xx, yy, Z, alpha=0.4, cmap='RdYlBu')\n    axes[i].scatter(X[:, 0], X[:, 1], c=y, edgecolors='k', cmap='RdYlBu')\n    axes[i].set_title(f'max_depth={depth}')\nplt.tight_layout()\n",
     "evaluator": {"requiredCalls": ["DecisionTreeClassifier", "plt.subplots", "np.meshgrid"]}, "score": 25},
    difficulty="intermediate", minutes=40,
)


# ============================================================
# M09 新增：SVM 与朴素贝叶斯
# ============================================================
M09_SVM = _lesson(
    "svm_classification", "m09-classical-classification", "SVM 与核函数对比",
    "对比线性、多项式、RBF 三种核函数在不同数据上的分类效果。",
    [
        _step("step-1", "线性 SVM 训练", "用 LinearSVC 训练并评估。",
              "生成 linear_svc、linear_acc。",
              "import pandas as pd\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.svm import LinearSVC\nfrom sklearn.metrics import accuracy_score\n# TODO\n",
              "import pandas as pd\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.svm import LinearSVC\nfrom sklearn.metrics import accuracy_score\ndata = pd.read_csv('iris.csv')\nX, y = data.drop('species', axis=1), data['species']\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)\nlinear_svc = LinearSVC(max_iter=2000, random_state=42).fit(X_train, y_train)\nlinear_acc = float(accuracy_score(y_test, linear_svc.predict(X_test)))\nprint('线性 SVM 准确率:', linear_acc)\n",
              {"requiredCalls": ["LinearSVC", "accuracy_score"],
               "requiredVariables": ["linear_svc", "linear_acc"],
               "expectedVariableNumeric": {"linear_acc": {"min": 0.7}}},
              ["SVM", "线性核", "最大间隔"]),
        _step("step-2", "三种核函数对比", "比较 linear、poly、rbf 三种核。",
              "生成 kernel_names、kernel_scores、best_kernel。",
              "import pandas as pd\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.svm import SVC\nfrom sklearn.metrics import accuracy_score\n# TODO\n",
              "import pandas as pd\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.svm import SVC\nfrom sklearn.metrics import accuracy_score\ndata = pd.read_csv('iris.csv')\nX, y = data.drop('species', axis=1), data['species']\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)\nkernels = {'linear': SVC(kernel='linear', random_state=42), 'poly': SVC(kernel='poly', degree=3, random_state=42), 'rbf': SVC(kernel='rbf', random_state=42)}\nkernel_names = list(kernels.keys())\nkernel_scores = {}\nfor name, svc in kernels.items():\n    svc.fit(X_train, y_train)\n    kernel_scores[name] = float(accuracy_score(y_test, svc.predict(X_test)))\nbest_kernel = max(kernel_scores, key=kernel_scores.get)\nprint(kernel_scores)\nprint('最优核:', best_kernel)\n",
              {"requiredCalls": ["SVC", "accuracy_score"],
               "requiredVariables": ["kernel_names", "kernel_scores", "best_kernel"]},
              ["RBF核", "多项式核", "核函数"], 12),
    ],
    {"id": "svm_challenge", "title": "挑战：手写 KNN 分类器",
     "description": "不依赖 sklearn，用欧氏距离手动实现 KNN，对 iris 两个特征预测。",
     "starterCode": "", "referenceAnswer": "import pandas as pd\nimport numpy as np\nfrom sklearn.model_selection import train_test_split\ndata = pd.read_csv('iris.csv')\nX = data[['sepal_length', 'sepal_width']].values\ny = data['species'].astype('category').cat.codes.values\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)\nk = 3\npredictions = []\nfor test_pt in X_test:\n    distances = np.sqrt(((X_train - test_pt)**2).sum(axis=1))\n    nearest = np.argsort(distances)[:k]\n    labels = y_train[nearest]\n    predictions.append(np.bincount(labels).argmax())\nmy_knn_acc = float((np.array(predictions) == y_test).mean())\nprint('手动 KNN 准确率:', my_knn_acc)\n",
     "evaluator": {"requiredCalls": ["np.sqrt", "np.argsort", "np.bincount"],
                  "requiredVariables": ["my_knn_acc"],
                  "expectedVariableNumeric": {"my_knn_acc": {"min": 0.5}}}, "score": 25},
    difficulty="intermediate", minutes=35,
)

M09_NAIVE_BAYES = _lesson(
    "naive_bayes_comparison", "m09-classical-classification", "朴素贝叶斯分类器对比",
    "对比高斯、多项式、伯努利三种朴素贝叶斯，理解各类分布假设的适用场景。",
    [
        _step("step-1", "高斯朴素贝叶斯", "训练 GaussianNB 并输出预测概率。",
              "生成 gnb_acc。",
              "import pandas as pd\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.naive_bayes import GaussianNB\nfrom sklearn.metrics import accuracy_score\n# TODO\n",
              "import pandas as pd\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.naive_bayes import GaussianNB\nfrom sklearn.metrics import accuracy_score\ndata = pd.read_csv('iris.csv')\nX, y = data.drop('species', axis=1), data['species']\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)\ngnb = GaussianNB().fit(X_train, y_train)\ngnb_acc = float(accuracy_score(y_test, gnb.predict(X_test)))\nprint('高斯贝叶斯准确率:', gnb_acc)\n",
              {"requiredCalls": ["GaussianNB", "accuracy_score"],
               "requiredVariables": ["gnb", "gnb_acc"],
               "expectedVariableNumeric": {"gnb_acc": {"min": 0.7}}},
              ["高斯分布", "先验概率"]),
        _step("step-2", "三种贝叶斯对比", "对比 Gaussian/Multinomial/Bernoulli NB。",
              "生成 bayes_scores。",
              "import pandas as pd\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.naive_bayes import GaussianNB, MultinomialNB, BernoulliNB\nfrom sklearn.metrics import accuracy_score\nfrom sklearn.preprocessing import MinMaxScaler\n# TODO\n",
              "import pandas as pd\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.naive_bayes import GaussianNB, MultinomialNB, BernoulliNB\nfrom sklearn.metrics import accuracy_score\nfrom sklearn.preprocessing import MinMaxScaler\ndata = pd.read_csv('iris.csv')\nX, y = data.drop('species', axis=1), data['species']\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)\nX_train_mm = MinMaxScaler().fit_transform(X_train)\nX_test_mm = MinMaxScaler().fit_transform(X_test)\nbayes_scores = {}\nfor name, model in [('Gaussian', GaussianNB()), ('Multinomial', MultinomialNB()), ('Bernoulli', BernoulliNB())]:\n    if name == 'Gaussian':\n        model.fit(X_train, y_train)\n        bayes_scores[name] = float(accuracy_score(y_test, model.predict(X_test)))\n    else:\n        model.fit(X_train_mm, y_train)\n        bayes_scores[name] = float(accuracy_score(y_test, model.predict(X_test_mm)))\nprint(bayes_scores)\n",
              {"requiredCalls": ["GaussianNB", "MultinomialNB", "BernoulliNB", "accuracy_score"],
               "requiredVariables": ["bayes_scores"]},
              ["多项式分布", "伯努利分布"], 12),
    ],
    {"id": "nb_challenge", "title": "挑战：手写 Sigmoid 并计算对数损失",
     "description": "实现 sigmoid 函数，计算 5 个样本的对数损失。",
     "starterCode": "", "referenceAnswer": "import numpy as np\ndef sigmoid(z):\n    return 1 / (1 + np.exp(-z))\ny_true = np.array([1, 0, 1, 1, 0])\ny_prob = np.array([0.9, 0.1, 0.8, 0.7, 0.3])\neps = 1e-15\ny_prob_clipped = np.clip(y_prob, eps, 1 - eps)\nlog_loss = float(-np.mean(y_true * np.log(y_prob_clipped) + (1 - y_true) * np.log(1 - y_prob_clipped)))\nprint('对数损失:', log_loss)\n",
     "evaluator": {"requiredCalls": ["np.exp", "np.log", "np.clip", "np.mean"],
                  "requiredVariables": ["sigmoid", "log_loss"],
                  "expectedVariableNumeric": {"log_loss": {"min": 0.1, "max": 0.4}}}, "score": 25},
    difficulty="intermediate", minutes=35,
)


# ============================================================
# M10 新增：正则化回归与回归指标
# ============================================================
M10_REGULARIZED_REG = _lesson(
    "regularized_regression", "m10-regression", "正则化回归：Ridge、Lasso 与弹性网络",
    "对比 Ridge/Lasso/ElasticNet，理解 L1/L2 惩罚对系数压缩和特征选择的影响。",
    [
        _step("step-1", "Ridge 与 Lasso 回归", "对 diabetes 数据训练 Ridge 和 Lasso，对比系数稀疏性。",
              "生成 ridge_coef、lasso_coef、non_zero_count。",
              "import pandas as pd\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.linear_model import Ridge, Lasso\nimport numpy as np\n# TODO\n",
              "import pandas as pd\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.linear_model import Ridge, Lasso\nimport numpy as np\ndata = pd.read_csv('diabetes.csv')\nX, y = data.drop('target', axis=1), data['target']\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\nridge = Ridge(alpha=1.0).fit(X_train, y_train)\nlasso = Lasso(alpha=0.1, max_iter=5000).fit(X_train, y_train)\nridge_coef = ridge.coef_\nlasso_coef = lasso.coef_\nnon_zero_count = int((np.abs(lasso_coef) > 1e-5).sum())\nprint('Ridge 系数:', ridge_coef.round(3))\nprint('Lasso 系数:', lasso_coef.round(3))\nprint('Lasso 非零系数数:', non_zero_count)\n",
              {"requiredCalls": ["Ridge", "Lasso"], "requiredVariables": ["ridge_coef", "lasso_coef", "non_zero_count"],
               "expectedVariableNumeric": {"non_zero_count": {"min": 1, "max": 10}}},
              ["Ridge", "Lasso", "特征选择"]),
        _step("step-2", "多项式回归与过拟合", "构造数据做不同阶多项式回归，观察欠拟合/过拟合。",
              "生成 degrees、train_scores、test_scores。",
              "# TODO: 多项式回归\n",
              "import numpy as np\nfrom sklearn.linear_model import LinearRegression\nfrom sklearn.preprocessing import PolynomialFeatures\nfrom sklearn.metrics import mean_squared_error\nnp.random.seed(42)\nX = np.linspace(0, 10, 30).reshape(-1, 1)\ny = np.sin(X.ravel()) + np.random.normal(0, 0.1, 30)\ntrain_size = 20\nX_train, y_train = X[:train_size], y[:train_size]\nX_test, y_test = X[train_size:], y[train_size:]\ndegrees = [1, 5, 15]\ntrain_scores = []\ntest_scores = []\nfor d in degrees:\n    X_poly = PolynomialFeatures(degree=d).fit_transform(X_train)\n    X_test_poly = PolynomialFeatures(degree=d).fit_transform(X_test)\n    model = LinearRegression().fit(X_poly, y_train)\n    train_scores.append(float(mean_squared_error(y_train, model.predict(X_poly))))\n    test_scores.append(float(mean_squared_error(y_test, model.predict(X_test_poly))))\nprint('阶数:', degrees)\nprint('训练MSE:', train_scores)\nprint('测试MSE:', test_scores)\n",
              {"requiredCalls": ["PolynomialFeatures", "LinearRegression", "mean_squared_error"],
               "requiredVariables": ["degrees", "train_scores", "test_scores"]},
              ["多项式", "欠拟合", "过拟合"], 12),
    ],
    {"id": "reg_challenge", "title": "挑战：弹性网络系数路径",
     "description": "对比 alpha=0.01, 0.1, 1.0 三种 ElasticNet，统计非零系数数量。",
     "starterCode": "", "referenceAnswer": "import pandas as pd\nimport numpy as np\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.linear_model import ElasticNet\ndata = pd.read_csv('diabetes.csv')\nX, y = data.drop('target', axis=1), data['target']\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\nalphas = [0.01, 0.1, 1.0]\ncoefs = []\nfor alpha in alphas:\n    enet = ElasticNet(alpha=alpha, l1_ratio=0.5, max_iter=5000).fit(X_train, y_train)\n    coefs.append(enet.coef_.tolist())\nfor i, alpha in enumerate(alphas):\n    non_zero = sum(1 for c in coefs[i] if abs(c) > 1e-5)\n    print(f'alpha={alpha}: 非零系数={non_zero}')\n",
     "evaluator": {"requiredCalls": ["ElasticNet"], "requiredVariables": ["alphas", "coefs"]}, "score": 25},
    difficulty="intermediate", minutes=40,
)

M10_METRICS_REG = _lesson(
    "regression_metrics", "m10-regression", "回归指标与残差诊断",
    "批量计算 MAE/MSE/RMSE/R²，绘制残差分布图诊断模型。",
    [
        _step("step-1", "批量计算回归指标", "训练线性回归，计算 MAE、MSE、RMSE、R²。",
              "生成 mae、mse、rmse、r2。",
              "import pandas as pd\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.linear_model import LinearRegression\nfrom sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score\nimport numpy as np\n# TODO\n",
              "import pandas as pd\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.linear_model import LinearRegression\nfrom sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score\nimport numpy as np\ndata = pd.read_csv('diabetes.csv')\nX, y = data.drop('target', axis=1), data['target']\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\nmodel = LinearRegression().fit(X_train, y_train)\ny_pred = model.predict(X_test)\nmae = float(mean_absolute_error(y_test, y_pred))\nmse = float(mean_squared_error(y_test, y_pred))\nrmse = float(np.sqrt(mse))\nr2 = float(r2_score(y_test, y_pred))\nprint(f'MAE={mae:.2f} MSE={mse:.2f} RMSE={rmse:.2f} R2={r2:.3f}')\n",
              {"requiredCalls": ["mean_absolute_error", "mean_squared_error", "r2_score", "np.sqrt"],
               "requiredVariables": ["mae", "mse", "rmse", "r2"],
               "expectedVariableNumeric": {"r2": {"min": 0.1, "max": 1.01}}},
              ["MAE", "MSE", "RMSE", "R²"]),
        _step("step-2", "残差诊断", "计算残差并绘制残差分布直方图和散点图。",
              "生成 residuals、residual_mean。",
              "# TODO: 残差诊断\n",
              "import pandas as pd\nimport matplotlib.pyplot as plt\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.linear_model import LinearRegression\nimport numpy as np\ndata = pd.read_csv('diabetes.csv')\nX, y = data.drop('target', axis=1), data['target']\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\nmodel = LinearRegression().fit(X_train, y_train)\ny_pred = model.predict(X_test)\nresiduals = y_test - y_pred\nresidual_mean = float(residuals.mean())\nplt.figure(figsize=(12, 4))\nplt.subplot(1, 2, 1)\nplt.hist(residuals, bins=15, edgecolor='black')\nplt.title('Residual Distribution')\nplt.subplot(1, 2, 2)\nplt.scatter(y_pred, residuals, alpha=0.6)\nplt.axhline(y=0, color='r', linestyle='--')\nplt.xlabel('Predicted')\nplt.ylabel('Residuals')\nplt.tight_layout()\nprint('残差均值:', residual_mean)\n",
              {"requiredCalls": ["LinearRegression", "plt.hist", "plt.scatter"],
               "requiredVariables": ["residuals", "residual_mean"]},
              ["残差", "同方差", "模型诊断"], 12),
    ],
    {"id": "reg_metrics_challenge", "title": "挑战：回归全流程项目",
     "description": "完成回归全流程：训练、预测、四指标输出、残差均值。保存 mae/mse/rmse/r2 和 residual_mean。",
     "starterCode": "", "referenceAnswer": "import pandas as pd\nimport numpy as np\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.linear_model import LinearRegression\nfrom sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score\ndata = pd.read_csv('diabetes.csv')\nX, y = data.drop('target', axis=1), data['target']\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\nmodel = LinearRegression().fit(X_train, y_train)\ny_pred = model.predict(X_test)\nmae = float(mean_absolute_error(y_test, y_pred))\nmse = float(mean_squared_error(y_test, y_pred))\nrmse = float(np.sqrt(mse))\nr2 = float(r2_score(y_test, y_pred))\nresiduals = y_test - y_pred\nresidual_mean = float(residuals.mean())\nprint(f'MAE={mae:.2f} MSE={mse:.2f} RMSE={rmse:.2f} R2={r2:.3f}')\nprint(f'残差均值={residual_mean:.3f}')\n",
     "evaluator": {"requiredCalls": ["mean_absolute_error", "mean_squared_error", "r2_score"],
                  "requiredVariables": ["mae", "mse", "rmse", "r2", "residual_mean"],
                  "expectedVariableNumeric": {"r2": {"min": 0.1}}}, "score": 25},
    difficulty="intermediate", minutes=35,
)


# ============================================================
# M11 新增：集成学习对比
# ============================================================
M11_GBDT = _lesson(
    "gbdt_ensemble_comparison", "m11-ensemble-neural-network", "梯度提升与集成学习对比",
    "对比 AdaBoost、GBDT、RandomForest，深入理解 Boosting 与 Bagging 的差异。",
    [
        _step("step-1", "AdaBoost 分类器", "训练 AdaBoostClassifier 并查看特征重要性。",
              "生成 ada_acc、ada_importances。",
              "import pandas as pd\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.ensemble import AdaBoostClassifier\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.metrics import accuracy_score\n# TODO\n",
              "import pandas as pd\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.ensemble import AdaBoostClassifier\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.metrics import accuracy_score\ndata = pd.read_csv('wine.csv')\nX, y = data.drop('target', axis=1), data['target']\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\nada = AdaBoostClassifier(DecisionTreeClassifier(max_depth=2), n_estimators=100, random_state=42)\nada.fit(X_train, y_train)\nada_acc = float(accuracy_score(y_test, ada.predict(X_test)))\nada_importances = ada.feature_importances_.tolist()\nprint('AdaBoost 准确率:', ada_acc)\nprint('特征重要性:', [round(x, 3) for x in ada_importances])\n",
              {"requiredCalls": ["AdaBoostClassifier", "DecisionTreeClassifier", "accuracy_score"],
               "requiredVariables": ["ada", "ada_acc", "ada_importances"],
               "expectedVariableNumeric": {"ada_acc": {"min": 0.7}}},
              ["AdaBoost", "弱学习器"]),
        _step("step-2", "GBDT 与 RF 对比", "对比 GradientBoostingClassifier 与 RandomForestClassifier。",
              "生成 gb_acc、rf_acc。",
              "# TODO: 对比 GBDT 和 RF\n",
              "import pandas as pd\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.ensemble import GradientBoostingClassifier, RandomForestClassifier\nfrom sklearn.metrics import accuracy_score\ndata = pd.read_csv('wine.csv')\nX, y = data.drop('target', axis=1), data['target']\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\ngb = GradientBoostingClassifier(n_estimators=100, learning_rate=0.1, max_depth=3, random_state=42)\nrf = RandomForestClassifier(n_estimators=100, random_state=42)\ngb.fit(X_train, y_train)\nrf.fit(X_train, y_train)\ngb_acc = float(accuracy_score(y_test, gb.predict(X_test)))\nrf_acc = float(accuracy_score(y_test, rf.predict(X_test)))\nprint(f'GBDT={gb_acc:.3f} RF={rf_acc:.3f}')\n",
              {"requiredCalls": ["GradientBoostingClassifier", "RandomForestClassifier", "accuracy_score"],
               "requiredVariables": ["gb_acc", "rf_acc"],
               "expectedVariableNumeric": {"gb_acc": {"min": 0.7, "max": 1.01}, "rf_acc": {"min": 0.7, "max": 1.01}}},
              ["GBDT", "学习率", "Bagging vs Boosting"], 12),
    ],
    {"id": "gbdt_challenge", "title": "挑战：激活函数对比",
     "description": "绘制 Sigmoid/Tanh/ReLU 曲线，用梯度下降手写线性回归。",
     "starterCode": "", "referenceAnswer": "import numpy as np\nimport matplotlib.pyplot as plt\nx = np.linspace(-5, 5, 100)\nplt.figure(figsize=(12, 4))\nplt.subplot(1, 3, 1)\nplt.plot(x, 1/(1+np.exp(-x))); plt.title('Sigmoid')\nplt.subplot(1, 3, 2)\nplt.plot(x, np.tanh(x)); plt.title('Tanh')\nplt.subplot(1, 3, 3)\nplt.plot(x, np.maximum(0, x)); plt.title('ReLU')\nplt.tight_layout()\nX = np.array([[1, 2], [2, 3], [3, 4]])\ny = np.array([3, 5, 7])\nw = np.zeros(2)\nfor _ in range(100):\n    grad = -2 * X.T.dot(y - X.dot(w)) / len(y)\n    w -= 0.01 * grad\nprint('权重:', w)\n",
     "evaluator": {"requiredCalls": ["np.exp", "np.tanh", "np.maximum", "plt.plot"],
                  "requiredVariables": ["w"]}, "score": 25},
    difficulty="intermediate", minutes=40,
)


# ============================================================
# M11 L6：Voting 与 Stacking 集成
# ============================================================
M11_VOTING_STACKING = _lesson(
    "voting_stacking_ensemble", "m11-ensemble-neural-network", "Voting 与 Stacking 集成",
    "构建 VotingClassifier（硬/软投票）和 StackingClassifier 两层集成模型。",
    [
        _step("step-1", "VotingClassifier 集成", "构建硬投票和软投票分类器对比。",
              "生成 hard_acc、soft_acc。",
              "import pandas as pd\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.ensemble import VotingClassifier\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.svm import SVC\nfrom sklearn.metrics import accuracy_score\n# TODO\n",
              "import pandas as pd\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.ensemble import VotingClassifier\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.svm import SVC\nfrom sklearn.metrics import accuracy_score\ndata = pd.read_csv('iris.csv')\nX, y = data.drop('species', axis=1), data['species']\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)\nestimators = [('dt', DecisionTreeClassifier(max_depth=3, random_state=42)), ('lr', LogisticRegression(max_iter=1000)), ('svc', SVC(probability=True, random_state=42))]\nhard_voter = VotingClassifier(estimators, voting='hard')\nsoft_voter = VotingClassifier(estimators, voting='soft')\nhard_voter.fit(X_train, y_train)\nsoft_voter.fit(X_train, y_train)\nhard_acc = float(accuracy_score(y_test, hard_voter.predict(X_test)))\nsoft_acc = float(accuracy_score(y_test, soft_voter.predict(X_test)))\nprint(f'硬投票:{hard_acc:.3f} 软投票:{soft_acc:.3f}')\n",
              {"requiredCalls": ["VotingClassifier", "accuracy_score"],
               "requiredVariables": ["hard_acc", "soft_acc"],
               "expectedVariableNumeric": {"hard_acc": {"min": 0.7}, "soft_acc": {"min": 0.7}}},
              ["投票分类", "硬投票", "软投票"]),
        _step("step-2", "StackingClassifier 两层集成", "构建 Stacking 两层集成模型。",
              "生成 stacking_acc、base_models。",
              "# TODO: Stacking 集成\n",
              "import pandas as pd\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.ensemble import StackingClassifier\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.svm import SVC\nfrom sklearn.metrics import accuracy_score\ndata = pd.read_csv('iris.csv')\nX, y = data.drop('species', axis=1), data['species']\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)\nbase_models = [('dt', DecisionTreeClassifier(max_depth=3, random_state=42)), ('svc', SVC(probability=True, random_state=42))]\nstacking = StackingClassifier(estimators=base_models, final_estimator=LogisticRegression(max_iter=1000), cv=5)\nstacking.fit(X_train, y_train)\nstacking_acc = float(accuracy_score(y_test, stacking.predict(X_test)))\nprint(f'Stacking 准确率:{stacking_acc:.3f}')\n",
              {"requiredCalls": ["StackingClassifier", "accuracy_score"],
               "requiredVariables": ["base_models", "stacking_acc"],
               "expectedVariableNumeric": {"stacking_acc": {"min": 0.7}}},
              ["Stacking", "两层集成"], 12),
    ],
    {"id": "voting_stacking_challenge", "title": "挑战：集成策略对比",
     "description": "在同一数据集上比较单模型、硬投票、软投票和Stacking四种策略，找出最优方案。",
     "starterCode": "", "referenceAnswer": "import pandas as pd\nfrom sklearn.model_selection import train_test_split, cross_val_score\nfrom sklearn.ensemble import VotingClassifier, StackingClassifier\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.linear_model import LogisticRegression\nfrom sklearn.svm import SVC\ndata = pd.read_csv('iris.csv')\nX, y = data.drop('species', axis=1), data['species']\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.25, random_state=42)\ndt = DecisionTreeClassifier(max_depth=3, random_state=42)\nmodels = {'DT': dt, 'HardVote': VotingClassifier([('dt', dt), ('lr', LogisticRegression(max_iter=1000)), ('svc', SVC(probability=True, random_state=42))], voting='hard'), 'SoftVote': VotingClassifier([('dt', dt), ('lr', LogisticRegression(max_iter=1000)), ('svc', SVC(probability=True, random_state=42))], voting='soft'), 'Stacking': StackingClassifier([('dt', dt), ('svc', SVC(probability=True, random_state=42))], final_estimator=LogisticRegression(max_iter=1000), cv=5)}\nscores = {}\nfor name, model in models.items():\n    scores[name] = float(cross_val_score(model, X_train, y_train, cv=5).mean())\nbest_model = max(scores, key=scores.get)\nprint(scores)\nprint('最优:', best_model)\n",
     "evaluator": {"requiredCalls": ["VotingClassifier", "StackingClassifier", "cross_val_score"],
                  "requiredVariables": ["scores", "best_model"]}, "score": 25},
    difficulty="intermediate", minutes=35,
)


# ============================================================
# M11 L16：PyTorch MLP 分类实验
# ============================================================
M11_PYTORCH_MLP = _lesson(
    "pytorch_mlp_classification", "m11-ensemble-neural-network", "PyTorch MLP 分类实验",
    "使用 PyTorch 定义 nn.Module 网络结构，编写完整训练循环（前向传播、损失计算、反向传播、优化器更新）。",
    [
        _step("step-1", "定义网络结构", "定义继承自 nn.Module 的 MLP 类。",
              "生成 SimpleMLP 类和 input_dim、hidden_dim、output_dim 变量。",
              "import torch\nimport torch.nn as nn\n# TODO: 定义 MLP 网络\n",
              "import torch\nimport torch.nn as nn\n\nclass SimpleMLP(nn.Module):\n    def __init__(self, input_dim, hidden_dim, output_dim):\n        super(SimpleMLP, self).__init__()\n        self.fc1 = nn.Linear(input_dim, hidden_dim)\n        self.relu = nn.ReLU()\n        self.fc2 = nn.Linear(hidden_dim, output_dim)\n    \n    def forward(self, x):\n        x = self.fc1(x)\n        x = self.relu(x)\n        x = self.fc2(x)\n        return x\n\ninput_dim, hidden_dim, output_dim = 4, 16, 3\nmodel = SimpleMLP(input_dim, hidden_dim, output_dim)\nx_test = torch.randn(5, input_dim)\nout = model(x_test)\nprint('网络结构:')\nprint(model)\nprint('输出 shape:', out.shape)\n",
              {"requiredImports": ["torch", "torch.nn"],
               "requiredCalls": ["nn.Linear", "nn.ReLU", "nn.Module.__init__"],
               "requiredVariables": ["SimpleMLP", "model", "input_dim", "hidden_dim", "output_dim"]},
              ["nn.Module", "Linear", "ReLU", "forward"]),
        _step("step-2", "训练循环", "编写完整训练循环：加载鸢尾花数据、训练 MLP 并计算准确率。",
              "生成 final_acc。",
              "import torch\nimport torch.nn as nn\nimport torch.optim as optim\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.preprocessing import StandardScaler\nimport pandas as pd\nimport numpy as np\n# TODO: 训练 PyTorch MLP\n",
              "import torch\nimport torch.nn as nn\nimport torch.optim as optim\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.preprocessing import StandardScaler\nimport pandas as pd\nimport numpy as np\n\ndata = pd.read_csv('iris.csv')\nX = data.drop('species', axis=1).values.astype(np.float32)\ny = data['species'].astype('category').cat.codes.values.astype(np.int64)\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\nscaler = StandardScaler()\nX_train = scaler.fit_transform(X_train).astype(np.float32)\nX_test = scaler.transform(X_test).astype(np.float32)\n\nclass MLP(nn.Module):\n    def __init__(self, inp, hid, out):\n        super().__init__()\n        self.net = nn.Sequential(nn.Linear(inp, hid), nn.ReLU(), nn.Linear(hid, out))\n    def forward(self, x):\n        return self.net(x)\n\nmodel = MLP(4, 16, 3)\ncriterion = nn.CrossEntropyLoss()\noptimizer = optim.Adam(model.parameters(), lr=0.01)\n\nX_train_t = torch.from_numpy(X_train)\ny_train_t = torch.from_numpy(y_train)\nX_test_t = torch.from_numpy(X_test)\ny_test_t = torch.from_numpy(y_test)\n\nfor epoch in range(200):\n    model.train()\n    optimizer.zero_grad()\n    outputs = model(X_train_t)\n    loss = criterion(outputs, y_train_t)\n    loss.backward()\n    optimizer.step()\n\nmodel.eval()\nwith torch.no_grad():\n    y_pred = model(X_test_t).argmax(dim=1)\n    final_acc = float((y_pred == y_test_t).float().mean())\nprint(f'PyTorch MLP 测试准确率: {final_acc:.3f}')\n",
              {"requiredCalls": ["nn.Sequential", "nn.CrossEntropyLoss", "optim.Adam", "optimizer.zero_grad", "loss.backward", "optimizer.step"],
               "requiredVariables": ["model", "final_acc"],
               "expectedVariableNumeric": {"final_acc": {"min": 0.7, "max": 1.01}}},
              ["训练循环", "CrossEntropyLoss", "Adam"], 14),
    ],
    {"id": "pytorch_mlp_challenge", "title": "挑战：调整网络宽度对比",
     "description": "对比 hidden_dim=8/16/32 三种配置的训练效果，输出各配置的最终准确率。",
     "starterCode": "", "referenceAnswer": "import torch\nimport torch.nn as nn\nimport torch.optim as optim\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.preprocessing import StandardScaler\nimport pandas as pd\nimport numpy as np\ndata = pd.read_csv('iris.csv')\nX = data.drop('species', axis=1).values.astype(np.float32)\ny = data['species'].astype('category').cat.codes.values.astype(np.int64)\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\nX_train = StandardScaler().fit_transform(X_train).astype(np.float32)\nX_test = StandardScaler().fit_transform(X_test).astype(np.float32)\nX_train_t = torch.from_numpy(X_train)\ny_train_t = torch.from_numpy(y_train)\nX_test_t = torch.from_numpy(X_test)\ny_test_t = torch.from_numpy(y_test)\nresults = {}\nfor hidden in [8, 16, 32]:\n    model = nn.Sequential(nn.Linear(4, hidden), nn.ReLU(), nn.Linear(hidden, 3))\n    opt = optim.Adam(model.parameters(), lr=0.01)\n    for _ in range(200):\n        model.train(); opt.zero_grad()\n        loss = nn.CrossEntropyLoss()(model(X_train_t), y_train_t)\n        loss.backward(); opt.step()\n    model.eval()\n    with torch.no_grad():\n        acc = float((model(X_test_t).argmax(dim=1) == y_test_t).float().mean())\n    results[hidden] = acc\nprint(results)\n",
     "evaluator": {"requiredCalls": ["nn.Sequential", "nn.CrossEntropyLoss", "optim.Adam"],
                  "requiredVariables": ["results"]}, "score": 25},
    difficulty="advanced", minutes=45,
)

# ============================================================
# M12 新增：Apriori 与 FP-Growth
# ============================================================
M12_APRIORI = _lesson(
    "apriori_fpgrowth", "m12-association-mining", "Apriori 算法与 FP-Growth",
    "用 mlxtend 实现 Apriori 频繁项集挖掘和关联规则生成。",
    [
        _step("step-1", "Apriori 频繁项集", "使用 mlxtend 的 apriori 挖掘频繁项集。",
              "生成 frequent_itemsets、rules。",
              "# TODO: Apriori 算法\n",
              "import pandas as pd\nfrom mlxtend.frequent_patterns import apriori, association_rules\nfrom mlxtend.preprocessing import TransactionEncoder\ntransactions = [['牛奶', '面包', '鸡蛋'], ['牛奶', '面包'], ['面包', '啤酒'], ['牛奶', '鸡蛋'], ['牛奶', '面包', '啤酒'], ['面包', '鸡蛋']]\nte = TransactionEncoder()\nte_ary = te.fit(transactions).transform(transactions)\ndf = pd.DataFrame(te_ary, columns=te.columns_)\nfrequent_itemsets = apriori(df, min_support=0.3, use_colnames=True)\nrules = association_rules(frequent_itemsets, metric='confidence', min_threshold=0.5, num_itemsets=len(frequent_itemsets))\nprint('频繁项集:')\nprint(frequent_itemsets)\n",
              {"requiredImports": ["pandas", "mlxtend"],
               "requiredCalls": ["TransactionEncoder", "apriori", "association_rules"],
               "requiredVariables": ["frequent_itemsets", "rules"],
               "variableTypes": {"frequent_itemsets": "DataFrame"}},
              ["Apriori", "支持度"]),
        _step("step-2", "FP-Growth 对比", "对比 FP-Growth 和 Apriori。",
              "生成 fpg_itemsets、fp_count、apriori_count。",
              "# TODO: FP-Growth\n",
              "import pandas as pd\nfrom mlxtend.frequent_patterns import fpgrowth, apriori\nfrom mlxtend.preprocessing import TransactionEncoder\ntransactions = [['牛奶', '面包', '鸡蛋'], ['牛奶', '面包'], ['面包', '啤酒'], ['牛奶', '鸡蛋'], ['牛奶', '面包', '啤酒'], ['面包', '鸡蛋']]\nte = TransactionEncoder()\nte_ary = te.fit(transactions).transform(transactions)\ndf = pd.DataFrame(te_ary, columns=te.columns_)\nfpg_itemsets = fpgrowth(df, min_support=0.3, use_colnames=True)\nfp_count = len(fpg_itemsets)\napriori_itemsets = apriori(df, min_support=0.3, use_colnames=True)\napriori_count = len(apriori_itemsets)\nprint(f'FP-Growth 项集数:{fp_count}, Apriori 项集数:{apriori_count}')\n",
              {"requiredCalls": ["fpgrowth", "apriori"], "requiredVariables": ["fpg_itemsets", "fp_count", "apriori_count"]},
              ["FP-Growth", "FP树"], 12),
    ],
    {"id": "apriori_challenge", "title": "挑战：购物篮强规则筛选",
     "description": "找出所有 lift>1 的规则，按 lift 降序排列。",
     "starterCode": "", "referenceAnswer": "import pandas as pd\nfrom mlxtend.frequent_patterns import apriori, association_rules\nfrom mlxtend.preprocessing import TransactionEncoder\ntransactions = [['牛奶', '面包', '鸡蛋'], ['牛奶', '面包'], ['面包', '啤酒'], ['牛奶', '鸡蛋'], ['牛奶', '面包', '啤酒'], ['面包', '鸡蛋']]\nte = TransactionEncoder()\nt_encoded = pd.DataFrame(te.fit(transactions).transform(transactions), columns=te.columns_)\nfi = apriori(t_encoded, min_support=0.3, use_colnames=True)\nall_rules = association_rules(fi, metric='lift', min_threshold=0.5, num_itemsets=len(fi))\nstrong = all_rules[all_rules['lift'] > 1].sort_values('lift', ascending=False)\nprint(strong[['antecedents', 'consequents', 'support', 'confidence', 'lift']])\n",
     "evaluator": {"requiredCalls": ["apriori", "association_rules"], "requiredVariables": ["strong"]}, "score": 25},
    difficulty="intermediate", minutes=35,
)


# ============================================================
# M13 新增：K-Means 与 GMM
# ============================================================
M13_KMEANS = _lesson(
    "kmeans_clustering_iris", "m13-clustering", "K-Means 聚类与簇评估",
    "训练 K-Means，用肘部法和轮廓系数选择最优 K，结合层次聚类对比分析。",
    [
        _step("step-1", "K-Means 与肘部法", "对 iris 做 K-Means，绘制肘部曲线。",
              "生成 inertias、best_k。",
              "# TODO: K-Means 肘部法\n",
              "import pandas as pd\nfrom sklearn.cluster import KMeans\nimport matplotlib.pyplot as plt\ndata = pd.read_csv('iris.csv')\nX = data.drop('species', axis=1)\nKs = range(1, 8)\ninertias = []\nfor k in Ks:\n    km = KMeans(n_clusters=k, random_state=42, n_init=10).fit(X)\n    inertias.append(float(km.inertia_))\nplt.figure(figsize=(8, 4))\nplt.plot(Ks, inertias, 'bo-')\nplt.xlabel('K')\nplt.ylabel('Inertia')\nplt.tight_layout()\nbest_k = 3\nprint('SSE:', inertias)\nprint('最优 K:', best_k)\n",
              {"requiredCalls": ["KMeans", "plt.plot"],
               "requiredVariables": ["Ks", "inertias", "best_k"],
               "expectedVariableNumeric": {"best_k": {"min": 2, "max": 5}}},
              ["K-Means", "肘部法", "SSE"]),
        _step("step-2", "轮廓系数与层次聚类", "计算轮廓系数，对比层次聚类。",
              "生成 sil_scores、agg_score。",
              "# TODO: 轮廓系数\n",
              "import pandas as pd\nfrom sklearn.cluster import KMeans, AgglomerativeClustering\nfrom sklearn.metrics import silhouette_score\ndata = pd.read_csv('iris.csv')\nX = data.drop('species', axis=1)\nKs = [2, 3, 4, 5]\nsil_scores = []\nfor k in Ks:\n    km = KMeans(n_clusters=k, random_state=42, n_init=10)\n    labels = km.fit_predict(X)\n    sil_scores.append(float(silhouette_score(X, labels)))\nagg = AgglomerativeClustering(n_clusters=3)\nagg_labels = agg.fit_predict(X)\nagg_score = float(silhouette_score(X, agg_labels))\nprint('K 值:', Ks)\nprint('轮廓系数:', sil_scores)\nprint('层次聚类轮廓系数(K=3):', agg_score)\n",
              {"requiredCalls": ["KMeans", "AgglomerativeClustering", "silhouette_score"],
               "requiredVariables": ["sil_scores", "agg_score"],
               "expectedVariableNumeric": {"agg_score": {"min": 0.3, "max": 0.7}}},
              ["轮廓系数", "层次聚类"], 12),
    ],
    {"id": "kmeans_challenge", "title": "挑战：DBSCAN 调参",
     "description": "用 DBSCAN(eps=0.5, min_samples=5) 聚类，统计簇数和噪声数。",
     "starterCode": "", "referenceAnswer": "import pandas as pd\nfrom sklearn.cluster import DBSCAN\nfrom sklearn.preprocessing import StandardScaler\ndata = pd.read_csv('iris.csv')\nX = StandardScaler().fit_transform(data.drop('species', axis=1))\ndb = DBSCAN(eps=0.5, min_samples=5)\nlabels = db.fit_predict(X)\nnoise_count = int((labels == -1).sum())\ncluster_count = len(set(labels)) - (1 if -1 in labels else 0)\nprint(f'簇数:{cluster_count} 噪声数:{noise_count}')\n",
     "evaluator": {"requiredCalls": ["DBSCAN", "StandardScaler"],
                  "requiredVariables": ["labels", "noise_count", "cluster_count"]}, "score": 25},
    difficulty="intermediate", minutes=35,
)

M13_GMM = _lesson(
    "gmm_clustering", "m13-clustering", "高斯混合模型与软聚类",
    "使用 GMM 实现软聚类（概率归属），计算 ARI/NMI/DB 聚类评价指标。",
    [
        _step("step-1", "GMM 软聚类", "训练 GaussianMixture，输出概率归属。",
              "生成 gmm_labels、gmm_prob、max_prob_mean。",
              "# TODO: GMM 聚类\n",
              "import pandas as pd\nfrom sklearn.mixture import GaussianMixture\nimport numpy as np\ndata = pd.read_csv('iris.csv')\nX = data.drop('species', axis=1)\ngmm = GaussianMixture(n_components=3, random_state=42)\ngmm.fit(X)\ngmm_labels = gmm.predict(X)\ngmm_prob = gmm.predict_proba(X)\nmax_prob_mean = float(gmm_prob.max(axis=1).mean())\nprint('聚类标签:', gmm_labels[:10])\nprint('平均最大概率:', max_prob_mean)\n",
              {"requiredCalls": ["GaussianMixture", "gmm.predict", "gmm.predict_proba"],
               "requiredVariables": ["gmm_labels", "gmm_prob", "max_prob_mean"],
               "expectedVariableNumeric": {"max_prob_mean": {"min": 0.5, "max": 1.01}}},
              ["GMM", "软聚类", "概率归属"]),
        _step("step-2", "聚类评价指标", "计算 ARI、NMI、DB 指数。",
              "生成 ari、nmi、db_index。",
              "# TODO: 聚类评价\n",
              "import pandas as pd\nfrom sklearn.cluster import KMeans\nfrom sklearn.mixture import GaussianMixture\nfrom sklearn.metrics import adjusted_rand_score, normalized_mutual_info_score, davies_bouldin_score\ndata = pd.read_csv('iris.csv')\nX = data.drop('species', axis=1)\ny_true = data['species'].astype('category').cat.codes\nkm = KMeans(n_clusters=3, random_state=42, n_init=10)\nkm_labels = km.fit_predict(X)\nari = float(adjusted_rand_score(y_true, km_labels))\nnmi = float(normalized_mutual_info_score(y_true, km_labels))\ndb_index = float(davies_bouldin_score(X, km_labels))\nprint(f'ARI={ari:.3f} NMI={nmi:.3f} DB={db_index:.3f}')\n",
              {"requiredCalls": ["adjusted_rand_score", "normalized_mutual_info_score", "davies_bouldin_score"],
               "requiredVariables": ["ari", "nmi", "db_index"],
               "expectedVariableNumeric": {"ari": {"min": 0.5, "max": 1.01}}},
              ["ARI", "NMI", "Davies-Bouldin"], 12),
    ],
    {"id": "gmm_challenge", "title": "挑战：DBSCAN vs 层次聚类",
     "description": "同时运行 DBSCAN 和 AgglomerativeClustering，对比轮廓系数。",
     "starterCode": "", "referenceAnswer": "import pandas as pd\nfrom sklearn.cluster import DBSCAN, AgglomerativeClustering\nfrom sklearn.preprocessing import StandardScaler\nfrom sklearn.metrics import silhouette_score\ndata = pd.read_csv('iris.csv')\nX = StandardScaler().fit_transform(data.drop('species', axis=1))\ndb_labels = DBSCAN(eps=0.5, min_samples=5).fit_predict(X)\nagg_labels = AgglomerativeClustering(n_clusters=3).fit_predict(X)\ndb_sil = float(silhouette_score(X[db_labels != -1], db_labels[db_labels != -1])) if (db_labels != -1).sum() > 1 else 0\nagg_sil = float(silhouette_score(X, agg_labels))\nprint(f'DBSCAN 轮廓系数: {db_sil:.3f}')\nprint(f'层次聚类 轮廓系数: {agg_sil:.3f}')\n",
     "evaluator": {"requiredCalls": ["DBSCAN", "AgglomerativeClustering", "silhouette_score"],
                  "requiredVariables": ["db_sil", "agg_sil"]}, "score": 25},
    difficulty="intermediate", minutes=35,
)


# ============================================================
# M14 新增：Z-score/IQR/LOF 异常检测
# ============================================================
M14_ZSCORE_LOF = _lesson(
    "zscore_lof_outlier", "m14-anomaly-text-mining", "统计异常检测：Z-score、IQR 与 LOF",
    "用 Z-score 和 IQR 标记异常，再用 LOF 局部离群因子对比全局与局部检测。",
    [
        _step("step-1", "Z-score 与 IQR 异常检测", "对 wine 的 alcohol 列做 Z-score 和 IQR 检测。",
              "生成 z_outliers、iqr_outliers、z_count、iqr_count。",
              "import pandas as pd\nimport numpy as np\ndata = pd.read_csv('wine.csv')\n# TODO\n",
              "import pandas as pd\nimport numpy as np\ndata = pd.read_csv('wine.csv')\nalcohol = data['alcohol']\nz_scores = (alcohol - alcohol.mean()) / alcohol.std()\nz_outliers = alcohol[abs(z_scores) > 3]\nz_count = len(z_outliers)\nq1, q3 = alcohol.quantile(0.25), alcohol.quantile(0.75)\niqr_col = q3 - q1\nlower, upper = q1 - 1.5 * iqr_col, q3 + 1.5 * iqr_col\niqr_outliers = alcohol[(alcohol < lower) | (alcohol > upper)]\niqr_count = len(iqr_outliers)\nprint(f'Z-score 异常数: {z_count}, IQR 异常数: {iqr_count}')\n",
              {"requiredCalls": ["pd.read_csv", "data['alcohol'].mean", "data['alcohol'].quantile"],
               "requiredVariables": ["z_outliers", "iqr_outliers", "z_count", "iqr_count"]},
              ["Z-score", "IQR", "离群值"]),
        _step("step-2", "LOF 局部离群因子", "用 LocalOutlierFactor 检测局部异常。",
              "生成 lof_labels、lof_count。",
              "# TODO: LOF\n",
              "import pandas as pd\nfrom sklearn.neighbors import LocalOutlierFactor\ndata = pd.read_csv('wine.csv')\nX = data.drop('target', axis=1)\nlof = LocalOutlierFactor(n_neighbors=20, contamination=0.05)\nlof_labels = lof.fit_predict(X)\nlof_count = int((lof_labels == -1).sum())\nprint('LOF 异常数:', lof_count)\n",
              {"requiredCalls": ["LocalOutlierFactor", "lof.fit_predict"],
               "requiredVariables": ["lof_labels", "lof_count"],
               "expectedVariableNumeric": {"lof_count": {"min": 1, "max": 30}}},
              ["LOF", "局部密度"], 12),
    ],
    {"id": "zscore_lof_challenge", "title": "挑战：四种方法异常检测对比",
     "description": "同时运行 Z-score/IQR/IsolationForest/LOF 四种方法，统计各方法检测到的异常数。",
     "starterCode": "", "referenceAnswer": "import pandas as pd\nimport numpy as np\nfrom sklearn.ensemble import IsolationForest\nfrom sklearn.neighbors import LocalOutlierFactor\ndata = pd.read_csv('wine.csv')\nX = data.drop('target', axis=1)\nz = abs((X - X.mean()) / X.std()) > 3\niqr_q1, iqr_q3 = X.quantile(0.25), X.quantile(0.75)\niqr_col = iqr_q3 - iqr_q1\niqr_out = (X < iqr_q1 - 1.5 * iqr_col) | (X > iqr_q3 + 1.5 * iqr_col)\nif_labels = IsolationForest(contamination=0.05, random_state=42).fit_predict(X)\nlof_labels = LocalOutlierFactor(n_neighbors=20, contamination=0.05).fit_predict(X)\nmethods = {'zscore': int(z.any(axis=1).sum()), 'iqr': int(iqr_out.any(axis=1).sum()), 'iforest': int((if_labels==-1).sum()), 'lof': int((lof_labels==-1).sum())}\nprint(methods)\n",
     "evaluator": {"requiredCalls": ["IsolationForest", "LocalOutlierFactor"], "requiredVariables": ["methods"]}, "score": 25},
    difficulty="intermediate", minutes=35,
)


# ============================================================
# M15 新增：模型部署
# ============================================================
M15_DEPLOY = _lesson(
    "model_deployment", "m15-capstone", "模型序列化与部署",
    "掌握 pickle/joblib 模型保存加载，编写可复现推理函数，理解模型版本管理。",
    [
        _step("step-1", "模型保存与加载", "训练决策树并用 joblib 保存加载验证。",
              "生成 save_path、loaded_acc。",
              "import pandas as pd\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.metrics import accuracy_score\nimport joblib\nimport os\n# TODO\n",
              "import pandas as pd\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.tree import DecisionTreeClassifier\nfrom sklearn.metrics import accuracy_score\nimport joblib\nimport os\ndata = pd.read_csv('iris.csv')\nX, y = data.drop('species', axis=1), data['species']\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\nmodel = DecisionTreeClassifier(max_depth=3, random_state=42).fit(X_train, y_train)\nsave_path = 'iris_model.joblib'\njoblib.dump(model, save_path)\nloaded = joblib.load(save_path)\nloaded_acc = float(accuracy_score(y_test, loaded.predict(X_test)))\nprint('保存路径:', save_path)\nprint('加载后准确率:', loaded_acc)\nif os.path.exists(save_path):\n    os.remove(save_path)\n",
              {"requiredCalls": ["joblib.dump", "joblib.load", "accuracy_score"],
               "requiredVariables": ["save_path", "loaded", "loaded_acc"],
               "expectedVariableNumeric": {"loaded_acc": {"min": 0.8, "max": 1.01}}},
              ["joblib", "序列化"]),
        _step("step-2", "编写推理函数", "定义 predict_species 推理函数。",
              "生成 predict_species 函数和 test_result。",
              "# TODO: 编写推理函数\n",
              "import pandas as pd\nfrom sklearn.tree import DecisionTreeClassifier\nimport numpy as np\ndata = pd.read_csv('iris.csv')\nmodel = DecisionTreeClassifier(max_depth=3, random_state=42).fit(data.drop('species', axis=1), data['species'])\ndef predict_species(features):\n    if isinstance(features, list):\n        features = np.array(features).reshape(1, -1)\n    return model.predict(features).tolist()\ntest_result = predict_species([5.1, 3.5, 1.4, 0.2])\nprint('预测结果:', test_result)\n",
              {"requiredCalls": ["DecisionTreeClassifier", "model.predict"],
               "requiredVariables": ["predict_species", "test_result"]},
              ["推理函数", "API接口"], 12),
    ],
    {"id": "deploy_challenge", "title": "挑战：完整数据挖掘项目",
     "description": "从 EDA 到部署：完成加载、预处理、训练、评估、保存和验证的全流程流水线。",
     "starterCode": "", "referenceAnswer": "import pandas as pd\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.ensemble import RandomForestClassifier\nfrom sklearn.metrics import accuracy_score\nimport joblib\nimport os\ndata = pd.read_csv('iris.csv')\nX, y = data.drop('species', axis=1), data['species']\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)\nmodel = RandomForestClassifier(n_estimators=100, random_state=42).fit(X_train, y_train)\ny_pred = model.predict(X_test)\nacc = float(accuracy_score(y_test, y_pred))\njoblib.dump(model, 'pipeline_model.joblib')\nloaded_model = joblib.load('pipeline_model.joblib')\nverify_acc = float(accuracy_score(y_test, loaded_model.predict(X_test)))\npipeline_result = {'accuracy': acc, 'verify_accuracy': verify_acc, 'equal': acc == verify_acc}\nprint(pipeline_result)\nif os.path.exists('pipeline_model.joblib'):\n    os.remove('pipeline_model.joblib')\n",
     "evaluator": {"requiredCalls": ["joblib.dump", "joblib.load", "accuracy_score"],
                  "requiredVariables": ["pipeline_result", "acc", "verify_acc"]}, "score": 25},
    difficulty="advanced", minutes=45,
)

# ============================================================
# M15 L6：SHAP 模型解释与特征重要性
# ============================================================
M15_SHAP = _lesson(
    "shap_model_explain", "m15-capstone", "SHAP 模型解释与特征重要性",
    "使用 SHAP TreeExplainer 绘制 Summary Plot 和 Force Plot，直观解释模型预测。",
    [
        _step("step-1", "SHAP Summary Plot", "训练随机森林并用 SHAP 输出特征重要性汇总图。",
              "生成 shap_values、feature_names。",
              "import pandas as pd\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.ensemble import RandomForestClassifier\nimport shap\nimport matplotlib.pyplot as plt\n# TODO: SHAP 分析\n",
              "import pandas as pd\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.ensemble import RandomForestClassifier\nimport shap\nimport matplotlib.pyplot as plt\ndata = pd.read_csv('iris.csv')\nX, y = data.drop('species', axis=1), data['species'].astype('category').cat.codes\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\nmodel = RandomForestClassifier(n_estimators=100, random_state=42).fit(X_train, y_train)\nexplainer = shap.TreeExplainer(model)\nshap_values = explainer.shap_values(X_test)\nfeature_names = list(X.columns)\nplt.figure(figsize=(10, 5))\nshap.summary_plot(shap_values[0], X_test, feature_names=feature_names, show=False)\nplt.tight_layout()\nprint('特征列表:', feature_names)\nprint('SHAP 值 shape:', [sv.shape for sv in shap_values])\n",
              {"requiredCalls": ["RandomForestClassifier", "shap.TreeExplainer", "explainer.shap_values", "shap.summary_plot"],
               "requiredVariables": ["explainer", "shap_values", "feature_names"]},
              ["SHAP", "TreeExplainer", "Summary Plot"]),
        _step("step-2", "SHAP Force Plot", "对单个样本绘制 Force Plot 展示特征贡献。",
              "生成 sample_idx、expected_value。",
              "import pandas as pd\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.ensemble import RandomForestClassifier\nimport shap\nimport matplotlib.pyplot as plt\n# TODO: Force Plot\n",
              "import pandas as pd\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.ensemble import RandomForestClassifier\nimport shap\nimport matplotlib.pyplot as plt\ndata = pd.read_csv('iris.csv')\nX, y = data.drop('species', axis=1), data['species'].astype('category').cat.codes\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\nmodel = RandomForestClassifier(n_estimators=100, random_state=42).fit(X_train, y_train)\nexplainer = shap.TreeExplainer(model)\nshap_values = explainer.shap_values(X_test)\nsample_idx = 0\nexpected_value = float(explainer.expected_value[0])\nplt.figure()\nshap.force_plot(expected_value, shap_values[0][sample_idx], X_test.iloc[sample_idx], feature_names=list(X.columns), matplotlib=True, show=False)\nplt.tight_layout()\nprint('期望值:', expected_value)\nprint('样本索引:', sample_idx)\nprint('样本特征:', X_test.iloc[sample_idx].to_dict())\n",
              {"requiredCalls": ["shap.TreeExplainer", "explainer.shap_values", "shap.force_plot"],
               "requiredVariables": ["sample_idx", "expected_value"]},
              ["Force Plot", "期望值"], 12),
    ],
    {"id": "shap_challenge", "title": "挑战：SHAP 依赖图与交互效应",
     "description": "对最重要的两个特征分别绘制 SHAP Dependence Plot。",
     "starterCode": "", "referenceAnswer": "import pandas as pd\nfrom sklearn.model_selection import train_test_split\nfrom sklearn.ensemble import RandomForestClassifier\nimport shap\nimport matplotlib.pyplot as plt\ndata = pd.read_csv('iris.csv')\nX, y = data.drop('species', axis=1), data['species'].astype('category').cat.codes\nX_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)\nmodel = RandomForestClassifier(n_estimators=100, random_state=42).fit(X_train, y_train)\nexplainer = shap.TreeExplainer(model)\nshap_values = explainer.shap_values(X_test)\nplt.figure(figsize=(12, 4))\nplt.subplot(1, 2, 1)\nshap.dependence_plot(0, shap_values[0], X_test, feature_names=list(X.columns), show=False)\nplt.subplot(1, 2, 2)\nshap.dependence_plot(1, shap_values[0], X_test, feature_names=list(X.columns), show=False)\nplt.tight_layout()\nprint('完成依赖图绘制')\n",
     "evaluator": {"requiredCalls": ["shap.TreeExplainer", "shap.dependence_plot"],
                  "requiredVariables": ["explainer"]}, "score": 25},
    difficulty="advanced", minutes=40,
)


# ============================================================
# M15 L10：FastAPI 模型推理接口部署
# ============================================================
M15_API_DEPLOY = _lesson(
    "fastapi_model_deploy", "m15-capstone", "FastAPI 模型推理接口部署",
    "使用 FastAPI 编写 Python 脚本，将训练好的模型封装为 RESTful API 接口。",
    [
        _step("step-1", "定义 API 请求与响应模型", "定义 Pydantic 输入输出结构，加载模型。",
              "生成 SpeciesRequest、SpeciesResponse 和 model_api。",
              "import pandas as pd\nfrom sklearn.tree import DecisionTreeClassifier\nfrom pydantic import BaseModel\nimport numpy as np\n# TODO: 定义 API 模型\n",
              "import pandas as pd\nfrom sklearn.tree import DecisionTreeClassifier\nfrom pydantic import BaseModel\nimport numpy as np\n\nclass SpeciesRequest(BaseModel):\n    sepal_length: float\n    sepal_width: float\n    petal_length: float\n    petal_width: float\n\nclass SpeciesResponse(BaseModel):\n    species_id: int\n    confidence: float\n\ndata = pd.read_csv('iris.csv')\nX = data.drop('species', axis=1)\ny = data['species'].astype('category').cat.codes\nmodel_api = DecisionTreeClassifier(max_depth=3, random_state=42).fit(X, y)\n\nsample = SpeciesRequest(sepal_length=5.1, sepal_width=3.5, petal_length=1.4, petal_width=0.2)\nfeatures = np.array([[sample.sepal_length, sample.sepal_width, sample.petal_length, sample.petal_width]])\npred = int(model_api.predict(features)[0])\nprob = float(model_api.predict_proba(features).max())\nresult = SpeciesResponse(species_id=pred, confidence=prob)\nprint(result.model_dump())\n",
              {"requiredCalls": ["DecisionTreeClassifier", "BaseModel", "model.predict", "model.predict_proba"],
               "requiredVariables": ["SpeciesRequest", "SpeciesResponse", "model_api", "result"]},
              ["Pydantic", "请求模型", "响应模型"]),
        _step("step-2", "构建 FastAPI 应用脚本", "编写完整的 FastAPI 应用。",
              "生成 app 对象和 predict 端点。",
              "from fastapi import FastAPI\nfrom pydantic import BaseModel\nimport pandas as pd\nfrom sklearn.tree import DecisionTreeClassifier\nimport numpy as np\n# TODO: 完整的 FastAPI 应用\n",
              "from fastapi import FastAPI\nfrom pydantic import BaseModel\nimport pandas as pd\nfrom sklearn.tree import DecisionTreeClassifier\nimport numpy as np\n\napp = FastAPI(title='Iris Classifier API')\n\nclass IrisFeatures(BaseModel):\n    sepal_length: float\n    sepal_width: float\n    petal_length: float\n    petal_width: float\n\nclass Prediction(BaseModel):\n    species_id: int\n    confidence: float\n\ndata = pd.read_csv('iris.csv')\nmodel = DecisionTreeClassifier(max_depth=3, random_state=42).fit(data.drop('species', axis=1), data['species'].astype('category').cat.codes)\n\n@app.get('/')\ndef root():\n    return {'message': 'Iris Classifier API', 'version': '1.0'}\n\n@app.post('/predict', response_model=Prediction)\ndef predict(features: IrisFeatures):\n    X = np.array([[features.sepal_length, features.sepal_width, features.petal_length, features.petal_width]])\n    pred_id = int(model.predict(X)[0])\n    conf = float(model.predict_proba(X).max())\n    return Prediction(species_id=pred_id, confidence=conf)\n\nprint('FastAPI 应用已定义，端点: /predict')\nprint('测试请求:', IrisFeatures(sepal_length=5.1, sepal_width=3.5, petal_length=1.4, petal_width=0.2).model_dump())\n",
              {"requiredCalls": ["FastAPI", "app.get", "app.post", "model.predict", "model.predict_proba"],
               "requiredVariables": ["app"]},
              ["FastAPI", "端点", "response_model"], 12),
    ],
    {"id": "api_deploy_challenge", "title": "挑战：添加健康检查和多模型端点",
     "description": "为 API 添加 /health 端点（返回运行状态和模型信息），用测试客户端验证 /predict。",
     "starterCode": "", "referenceAnswer": "from fastapi import FastAPI\nfrom fastapi.testclient import TestClient\nfrom pydantic import BaseModel\nimport pandas as pd\nfrom sklearn.tree import DecisionTreeClassifier\nimport numpy as np\n\napp = FastAPI()\n\nclass Features(BaseModel):\n    sepal_length: float\n    sepal_width: float\n    petal_length: float\n    petal_width: float\n\ndata = pd.read_csv('iris.csv')\nmodel = DecisionTreeClassifier(max_depth=3, random_state=42).fit(data.drop('species', axis=1), data['species'].astype('category').cat.codes)\n\n@app.get('/health')\ndef health():\n    return {'status': 'ok', 'model_type': 'DecisionTreeClassifier', 'feature_count': 4}\n\n@app.post('/predict')\ndef predict(f: Features):\n    X = np.array([[f.sepal_length, f.sepal_width, f.petal_length, f.petal_width]])\n    return {'species_id': int(model.predict(X)[0]), 'confidence': float(model.predict_proba(X).max())}\n\nclient = TestClient(app)\nhealth_resp = client.get('/health')\npredict_resp = client.post('/predict', json={'sepal_length': 5.1, 'sepal_width': 3.5, 'petal_length': 1.4, 'petal_width': 0.2})\nprint('Health:', health_resp.json())\nprint('Predict:', predict_resp.json())\n",
     "evaluator": {"requiredCalls": ["FastAPI", "TestClient", "app.get", "app.post", "client.get", "client.post"],
                  "requiredVariables": ["client", "health_resp", "predict_resp"]}, "score": 25},
    difficulty="advanced", minutes=45,
)

# M01（导论）、M03（统计基础）、M06（数据仓库）为纯理论模块，无代码训练任务。
# 仅保留以下可编程实训模块的课程：
MODULE_LESSONS: Dict[str, Dict[str, Any]] = {
    lesson["id"]: lesson for lesson in [
        # M02 Python基础（全小节均可代码实操）
        M02_PYTHON, M02_NUMPY, M02_PANDAS, M02_FILTER_SORT, M02_GROUP_PIVOT,
        # M04 可视化（全部小节可写代码）
        M04_EDA_VIZ, M04_ADVANCED_EDA,
        # M05 预处理（全部小节可编码训练）
        M05_PREPROCESSING, M05_SCALING_ENCODING, M05_OUTLIER_DEDUP,
        # M07 评估（全小节可代码）
        M07_EVALUATION, M07_ROC_GRIDSEARCH,
        # M08 决策树（全部小节可代码训练）
        M08_DECISION_TREE, M08_DT_PRUNE,
        # M09 经典分类（全小节可编码）
        M09_SVM, M09_NAIVE_BAYES,
        # M10 回归（全小节可编码）
        M10_REGULARIZED_REG, M10_METRICS_REG,
        # M11 集成学习（全小节可代码）
        M11_MLP, M11_GBDT, M11_VOTING_STACKING, M11_PYTORCH_MLP,
        # M12 关联分析（全部小节可编码）
        M12_ASSOCIATION, M12_APRIORI,
        # M13 聚类（全部小节可写代码）
        M13_KMEANS, M13_GMM,
        # M14 异常检测（全部小节可编码）
        M14_ANOMALY, M14_TEXT, M14_ZSCORE_LOF,
        # M15 综合项目（全小节可编码）
        M15_CAPSTONE, M15_DEPLOY, M15_SHAP, M15_API_DEPLOY,
    ]
}

