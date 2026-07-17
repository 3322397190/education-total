"""FastAPI应用入口"""
import sys
import io
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8')
sys.stderr = io.TextIOWrapper(sys.stderr.buffer, encoding='utf-8')

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from database import init_db
import os, json

class SafeJSONResponse(JSONResponse):
    """自定义JSON响应：使用 ensure_ascii=True 避免Windows下的surrogate编码问题"""
    def render(self, content) -> bytes:
        return json.dumps(
            content,
            ensure_ascii=True,
            allow_nan=False,
            indent=None,
            separators=(",", ":"),
        ).encode("utf-8")

# 创建应用
app = FastAPI(
    title="AI智能体 & 数据挖掘学习平台",
    description="个性化、伴随式、智能化的多学科学习平台API（AI智能体 + 数据挖掘）",
    version="2.0.0",
    default_response_class=SafeJSONResponse
)

# CORS中间件
# 部署时设置环境变量 CORS_ORIGIN=你的域名 可限制跨域来源
# 未设置时使用 ["*"] 允许所有来源（适合初始部署，后续建议指定具体域名）
_cors_origin = os.getenv("CORS_ORIGIN", "")
_allow_origins = [o.strip() for o in _cors_origin.split(",") if o.strip()] if _cors_origin else ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=_allow_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# 初始化数据库
init_db()

# 启动时检查数据文件完整性
print("[启动检查] 验证数据文件...")
from config import get_dataset_dir as _get_ds, get_knowledge_tags_path as _get_kt, get_resources_path as _get_rs, get_exercises_dir as _get_ex
_data_ok = True
_checks = [
    ("智能体题库: module_01", os.path.join(_get_ds("agent"), "module_01_智能体基础通识.json")),
    ("智能体知识标签", _get_kt("agent")),
    ("智能体资源索引", _get_rs("agent")),
    ("数据挖掘题库", os.path.join(_get_ds("datamining"), "question_bank_diverse.json")),
    ("数据挖掘知识标签", _get_kt("datamining")),
    ("数据挖掘资源索引", _get_rs("datamining")),
    ("数据库", os.path.join(os.path.dirname(__file__), "data", "learning_platform.db")),
]
for name, path in _checks:
    if os.path.exists(path):
        print(f"  [OK] {name}")
    else:
        print(f"  [缺失] {name} — 请确认文件已上传到服务器: {path}")
        _data_ok = False
if _data_ok:
    print("[启动检查] 全部数据文件就绪")
else:
    print("[启动检查] 警告: 部分数据文件缺失，相关功能将无法使用")

# 静态文件挂载
from fastapi.staticfiles import StaticFiles
from config import BOOK_RESOURCES_DIR

# 挂载学习资料目录（优先agent学科）
_MATERIALS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "agent", "learning_materials")
if os.path.isdir(_MATERIALS_DIR):
    app.mount("/static/materials", StaticFiles(directory=_MATERIALS_DIR), name="learning_materials")

# 挂载图书资源目录
os.makedirs(BOOK_RESOURCES_DIR, exist_ok=True)
app.mount("/static/books", StaticFiles(directory=BOOK_RESOURCES_DIR), name="book_resources")

# 注册路由
from routers import auth_router, diagnosis_router, qa_router, learning_router, analytics_router, resource_router, knowledge_router, llm_config_router, image_router
from routers import curriculum_router, quiz_router, experiment_router, project_router, paper_router, rag_router, coding_router

app.include_router(auth_router.router, prefix="/api/auth", tags=["认证"])
app.include_router(diagnosis_router.router, prefix="/api/diagnosis", tags=["学情诊断"])
app.include_router(qa_router.router, prefix="/api/qa", tags=["智能答疑"])
app.include_router(learning_router.router, prefix="/api/learning", tags=["伴随学习"])
app.include_router(analytics_router.router, prefix="/api/analytics", tags=["学情复盘"])
app.include_router(resource_router.router, prefix="/api/resources", tags=["资源推送"])
app.include_router(knowledge_router.router, prefix="/api/knowledge", tags=["知识点"])
app.include_router(llm_config_router.router, prefix="/api/llm-config", tags=["LLM配置"])
app.include_router(image_router.router, prefix="/api/images", tags=["图片生成"])
app.include_router(coding_router.router, prefix="/api/coding", tags=["编程实验室v2"])
app.include_router(curriculum_router.router, prefix="/api/curriculum", tags=["课程蓝图"])
app.include_router(quiz_router.router, prefix="/api/quiz", tags=["题库"])
app.include_router(experiment_router.router, prefix="/api/experiments", tags=["代码实验"])
app.include_router(project_router.router, prefix="/api/projects", tags=["综合项目"])
app.include_router(paper_router.router, prefix="/api/papers", tags=["综合试卷"])
app.include_router(rag_router.router, prefix="/api/rag", tags=["RAG智能问答"])


@app.get("/")
def root():
    return {"message": "AI智能体学科学习平台 API", "version": "1.0.0", "status": "running"}

@app.get("/api/health")
def health_check():
    return {"status": "healthy"}

@app.get("/api/debug/routes")
def debug_routes():
    """调试：列出所有已注册路由"""
    routes = []
    for r in app.router.routes:
        if hasattr(r, 'methods') and hasattr(r, 'path'):
            routes.append(f"{list(r.methods)} {r.path}")
        elif hasattr(r, 'path'):
            routes.append(f"[include] {r.path}")
    return {"routes": routes}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8000, reload=True)
