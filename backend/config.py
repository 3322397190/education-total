"""应用配置"""
import os

# JWT配置
SECRET_KEY = "ai-agent-learning-platform-secret-key-2024"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24 * 7  # 7天

# 数据库配置
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATABASE_PATH = os.path.join(BASE_DIR, "data", "learning_platform.db")

# 支持的学科
SUBJECTS = ["agent", "datamining"]
DEFAULT_SUBJECT = "agent"

# 学科名称映射
SUBJECT_NAMES = {
    "agent": "AI智能体",
    "datamining": "数据挖掘",
}


def get_data_dir(subject: str = None) -> str:
    """根据学科获取数据目录路径"""
    if not subject:
        subject = DEFAULT_SUBJECT
    if subject not in SUBJECTS:
        subject = DEFAULT_SUBJECT
    return os.path.join(BASE_DIR, "data", subject)


def get_knowledge_tags_path(subject: str = None) -> str:
    return os.path.join(get_data_dir(subject), "knowledge_tags.json")


def get_resources_path(subject: str = None) -> str:
    return os.path.join(get_data_dir(subject), "resources.json")


def get_dataset_dir(subject: str = None) -> str:
    """题库目录"""
    return os.path.join(get_data_dir(subject), "dataset")


def get_learning_materials_dir(subject: str = None) -> str:
    """学习资料目录"""
    return os.path.join(get_data_dir(subject), "learning_materials")


def get_exercises_dir(subject: str = None) -> str:
    """编程练习目录"""
    return os.path.join(get_data_dir(subject), "exercises")


# 保持向后兼容的默认路径
KNOWLEDGE_TAGS_PATH = get_knowledge_tags_path()
RESOURCES_PATH = get_resources_path()
DATASET_DIR = get_dataset_dir()
LEARNING_MATERIALS_DIR = get_learning_materials_dir()
EXERCISES_DIR = get_exercises_dir()

# 图书资源目录
BOOK_RESOURCES_DIR = os.path.join(os.path.dirname(BASE_DIR), "book_resources")
BOOK_RESOURCES_INDEX_PATH = os.path.join(BASE_DIR, "data", "book_resources.json")

# 出题配置
MAX_QUESTIONS_PER_QUIZ = 20
QUESTION_TYPES = ["单选", "多选", "判断", "简答", "填空", "代码实操"]
DIFFICULTY_LEVELS = ["Lv1入门", "Lv2中等", "Lv3高阶"]
LEARNING_STAGES = ["入门", "进阶", "高阶"]

# 知识点权重配置
WEAK_POINT_WEIGHT = 0.6   # 薄弱知识点出题权重
MASTERED_WEIGHT = 0.2     # 已掌握知识点出题权重
NORMAL_WEIGHT = 0.2       # 一般知识点出题权重
