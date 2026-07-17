"""知识点管理路由"""
import json
import os
from fastapi import APIRouter
from schemas import APIResponse
from config import get_knowledge_tags_path, get_dataset_dir, DEFAULT_SUBJECT

router = APIRouter()

# 学科维度定义
SUBJECT_CATEGORIES = {
    "agent": [
        {"name": "智能体基础通识", "module_id": "01"},
        {"name": "大模型与提示词工程", "module_id": "02"},
        {"name": "智能体四大核心能力模块", "module_id": "03"},
        {"name": "开发框架与工程实践", "module_id": "04"},
        {"name": "多智能体系统", "module_id": "05"},
        {"name": "评估安全与前沿拓展", "module_id": "06"},
    ],
    "datamining": [
        {"name": "数据挖掘基础", "module_id": "01"},
        {"name": "数据预处理", "module_id": "02"},
        {"name": "关联分析", "module_id": "03"},
        {"name": "分类与预测", "module_id": "04"},
        {"name": "聚类分析", "module_id": "05"},
        {"name": "模型评估", "module_id": "06"},
        {"name": "文本挖掘", "module_id": "07"},
        {"name": "推荐系统", "module_id": "08"},
        {"name": "异常检测", "module_id": "09"},
        {"name": "数据仓库", "module_id": "10"},
        {"name": "特征工程", "module_id": "11"},
        {"name": "探索性数据分析", "module_id": "12"},
        {"name": "Python数据分析", "module_id": "13"},
        {"name": "回归分析", "module_id": "14"},
        {"name": "综合项目", "module_id": "15"},
    ],
}


@router.get("/tags", response_model=APIResponse)
async def get_knowledge_tags(subject: str = None):
    """获取所有知识点标签"""
    if not subject:
        subject = DEFAULT_SUBJECT
    try:
        tags_path = get_knowledge_tags_path(subject)
        if not os.path.exists(tags_path):
            return APIResponse(data=[])
        with open(tags_path, 'r', encoding='utf-8') as f:
            tags = json.load(f)
        return APIResponse(data=tags)
    except Exception as e:
        return APIResponse(code=500, message=f"读取失败: {str(e)}")


@router.get("/categories", response_model=APIResponse)
async def get_categories(subject: str = None):
    """获取测评维度列表（根据学科返回不同模块）"""
    if not subject:
        subject = DEFAULT_SUBJECT
    categories = SUBJECT_CATEGORIES.get(subject, SUBJECT_CATEGORIES["agent"])
    return APIResponse(data=categories)
