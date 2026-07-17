"""实验 API：列表、详情、提交、进度"""
import json
import sqlite3
import time
from typing import Optional, List
from pathlib import Path
from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel

router = APIRouter()


def get_db():
    from database import get_db as _g
    return _g()


@router.get("")
def list_experiments(module_id: Optional[str] = None, limit: int = Query(50, le=200)):
    conn = get_db()
    sql = "SELECT id, module_id, title_zh, title_en, difficulty, estimated_minutes, tags, status FROM experiments WHERE 1=1"
    params = []
    if module_id:
        sql += " AND module_id=?"
        params.append(module_id)
    sql += f" LIMIT {limit}"
    rows = conn.execute(sql, params).fetchall()
    conn.close()
    items = []
    for r in rows:
        d = dict(r)
        try:
            d["tags"] = json.loads(d.get("tags") or "[]")
        except Exception:
            d["tags"] = []
        items.append(d)
    return {"success": True, "data": {"total": len(items), "items": items}}


@router.get("/{exp_id}")
def get_experiment(exp_id: str):
    conn = get_db()
    row = conn.execute("SELECT * FROM experiments WHERE id=?", (exp_id,)).fetchone()
    if not row:
        conn.close()
        raise HTTPException(404, "experiment not found")
    d = dict(row)
    for k in ("step_hints", "common_errors", "tags", "source_refs"):
        try:
            d[k] = json.loads(d.get(k) or "[]")
        except Exception:
            d[k] = []
    try:
        d["param_explain"] = json.loads(d.get("param_explain") or "{}")
    except Exception:
        d["param_explain"] = {}
    conn.close()
    return {"success": True, "data": d}


class SubmitReq(BaseModel):
    user_id: int
    code: str


@router.post("/{exp_id}/submit")
def submit_experiment(exp_id: str, req: SubmitReq):
    """提交实验代码：用沙箱跑一遍（与 coding_sandbox 复用），记录进度"""
    from services.coding_sandbox import SandboxExecutor

    conn = get_db()
    exp = conn.execute("SELECT * FROM experiments WHERE id=?", (exp_id,)).fetchone()
    if not exp:
        conn.close()
        raise HTTPException(404, "experiment not found")

    # 跑沙箱
    exe = SandboxExecutor()
    t0 = time.time()
    # dataset_dir: 把数据放到临时目录
    import tempfile, shutil
    tmpdir = tempfile.mkdtemp(prefix="exp_")
    try:
        # 复制数据集
        ds_dir = Path(__file__).resolve().parent.parent / "data" / "datasets"
        if ds_dir.is_dir():
            for f in ds_dir.iterdir():
                shutil.copy(f, tmpdir)
        res = exe.run(req.code, dataset_dir=tmpdir)
    finally:
        shutil.rmtree(tmpdir, ignore_errors=True)
    elapsed = time.time() - t0

    # 写进度
    completed = 0
    if res.get("success"):
        # 简单通过规则：没有 stderr 且有 stdout / 或 reference_code 字符串匹配
        completed = 1 if (res.get("stdout") or res.get("result")) else 0

    # 增量 attempts
    cur = conn.execute("SELECT * FROM code_lab_progress WHERE user_id=? AND experiment_id=?",
                       (req.user_id, exp_id)).fetchone()
    if cur:
        new_attempts = (cur["attempts"] or 0) + 1
        new_completed = 1 if (cur["completed"] or completed) else 0
        conn.execute("""UPDATE code_lab_progress
                       SET last_code=?, attempts=?, completed=?, updated_at=CURRENT_TIMESTAMP
                       WHERE id=?""",
                    (req.code, new_attempts, new_completed, cur["id"]))
    else:
        conn.execute("""INSERT INTO code_lab_progress
                       (user_id, experiment_id, last_code, attempts, completed)
                       VALUES (?,?,?,?,?)""",
                    (req.user_id, exp_id, req.code, 1, completed))
    conn.commit()
    conn.close()
    return {"success": True, "data": {
        "experiment_id": exp_id,
        "passed": bool(completed),
        "stdout": res.get("stdout", ""),
        "stderr": res.get("stderr", ""),
        "error_message": res.get("error_message", ""),
        "execution_time": round(elapsed, 2),
    }}


@router.get("/progress/{user_id}")
def get_progress(user_id: int):
    conn = get_db()
    rows = conn.execute("""SELECT p.*, e.title_zh, e.module_id
                           FROM code_lab_progress p
                           LEFT JOIN experiments e ON p.experiment_id=e.id
                           WHERE p.user_id=?""", (user_id,)).fetchall()
    conn.close()
    return {"success": True, "data": {
        "total": len(rows), "items": [dict(r) for r in rows]
    }}
