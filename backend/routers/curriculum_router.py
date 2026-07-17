"""课程蓝图 API：模块 / 课程 / 章节 / 术语"""
import json
from fastapi import APIRouter, HTTPException, Query
from typing import Optional

router = APIRouter()


def get_db():
    from database import get_db as _g
    return _g()


@router.get("/modules")
def list_modules():
    """15 个模块导航"""
    conn = get_db()
    rows = conn.execute("SELECT * FROM modules ORDER BY \"order\"").fetchall()
    conn.close()
    return {"success": True, "data": {
        "total": len(rows),
        "items": [dict(r) for r in rows],
    }}


@router.get("/modules/{module_id}")
def get_module(module_id: str):
    conn = get_db()
    m = conn.execute("SELECT * FROM modules WHERE id=?", (module_id,)).fetchone()
    if not m:
        conn.close()
        raise HTTPException(404, "module not found")
    lessons = conn.execute(
        "SELECT id, \"order\", slug, title_zh, title_en, status, estimated_minutes FROM lessons WHERE module_id=? ORDER BY \"order\"",
        (module_id,)
    ).fetchall()
    conn.close()
    return {"success": True, "data": {
        **dict(m),
        "lessons": [dict(r) for r in lessons],
    }}


@router.get("/lessons/{lesson_id}")
def get_lesson(lesson_id: str):
    """完整课程（带 prev/next 链接）"""
    conn = get_db()
    row = conn.execute("SELECT * FROM lessons WHERE id=?", (lesson_id,)).fetchone()
    if not row:
        conn.close()
        raise HTTPException(404, "lesson not found")
    d = dict(row)
    # JSON 反序列化
    for k in ("prerequisites", "learning_objectives", "sections", "formulas",
              "visualizations", "worked_examples", "code_labs",
              "common_mistakes", "checkpoints", "lesson_summary",
              "glossary", "related_lessons", "source_refs"):
        try:
            d[k] = json.loads(d.get(k) or "[]")
        except Exception:
            d[k] = []
    # 上一节/下一节摘要
    if d.get("prev_lesson_id"):
        prev = conn.execute(
            "SELECT id, title_zh, module_id FROM lessons WHERE id=?",
            (d["prev_lesson_id"],)
        ).fetchone()
        d["prev_lesson"] = dict(prev) if prev else None
    if d.get("next_lesson_id"):
        nxt = conn.execute(
            "SELECT id, title_zh, module_id FROM lessons WHERE id=?",
            (d["next_lesson_id"],)
        ).fetchone()
        d["next_lesson"] = dict(nxt) if nxt else None
    # 模块信息
    m = conn.execute("SELECT id, title_zh, title_en FROM modules WHERE id=?", (d["module_id"],)).fetchone()
    d["module"] = dict(m) if m else None
    conn.close()
    return {"success": True, "data": d}


@router.get("/glossary")
def list_glossary(q: Optional[str] = None, module_id: Optional[str] = None,
                  limit: int = Query(50, le=500)):
    conn = get_db()
    sql = "SELECT * FROM glossary WHERE 1=1"
    params = []
    if module_id:
        sql += " AND module_id=?"
        params.append(module_id)
    if q:
        sql += " AND (term_zh LIKE ? OR term_en LIKE ? OR definition_zh LIKE ?)"
        params.extend([f"%{q}%", f"%{q}%", f"%{q}%"])
    sql += f" LIMIT {limit}"
    rows = conn.execute(sql, params).fetchall()
    conn.close()
    return {"success": True, "data": {
        "total": len(rows), "items": [dict(r) for r in rows]
    }}


@router.get("/stats")
def curriculum_stats():
    conn = get_db()
    s = {
        "modules": conn.execute("SELECT count(*) FROM modules").fetchone()[0],
        "lessons": conn.execute("SELECT count(*) FROM lessons").fetchone()[0],
        "lessons_published": conn.execute("SELECT count(*) FROM lessons WHERE status='published'").fetchone()[0],
        "glossary": conn.execute("SELECT count(*) FROM glossary").fetchone()[0],
        "questions": conn.execute("SELECT count(*) FROM questions").fetchone()[0],
        "questions_published": conn.execute("SELECT count(*) FROM questions WHERE status='published'").fetchone()[0],
        "experiments": conn.execute("SELECT count(*) FROM experiments").fetchone()[0],
        "papers": conn.execute("SELECT count(*) FROM papers").fetchone()[0],
        "projects": conn.execute("SELECT count(*) FROM projects").fetchone()[0],
        "rag_documents": conn.execute("SELECT count(*) FROM rag_documents").fetchone()[0],
        "rag_chunks": conn.execute("SELECT count(*) FROM rag_chunks").fetchone()[0],
        "golden_qa": conn.execute("SELECT count(*) FROM golden_qa").fetchone()[0],
    }
    conn.close()
    return {"success": True, "data": s}
