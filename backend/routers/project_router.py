"""综合项目 API"""
import json
from fastapi import APIRouter, HTTPException, Query
from typing import Optional

router = APIRouter()


def get_db():
    from database import get_db as _g
    return _g()


@router.get("")
def list_projects(limit: int = Query(20, le=100)):
    conn = get_db()
    rows = conn.execute("""SELECT id, title_zh, title_en, description, module_ids,
                          difficulty, estimated_hours, tags, status
                          FROM projects ORDER BY id LIMIT ?""", (limit,)).fetchall()
    conn.close()
    items = []
    for r in rows:
        d = dict(r)
        for k in ("module_ids", "tags"):
            try:
                d[k] = json.loads(d.get(k) or "[]")
            except Exception:
                d[k] = []
        items.append(d)
    return {"success": True, "data": {"total": len(items), "items": items}}


@router.get("/{project_id}")
def get_project(project_id: str):
    conn = get_db()
    row = conn.execute("SELECT * FROM projects WHERE id=?", (project_id,)).fetchone()
    if not row:
        conn.close()
        raise HTTPException(404, "project not found")
    d = dict(row)
    for k in ("module_ids", "tags", "steps", "datasets"):
        try:
            d[k] = json.loads(d.get(k) or "[]")
        except Exception:
            d[k] = []
    conn.close()
    return {"success": True, "data": d}
