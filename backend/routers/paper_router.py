"""综合试卷 API"""
import json
from fastapi import APIRouter, HTTPException

router = APIRouter()


def get_db():
    from database import get_db as _g
    return _g()


@router.get("")
def list_papers():
    conn = get_db()
    rows = conn.execute("""SELECT id, title_zh, title_en, paper_type, time_limit_minutes,
                          total_questions, total_score, difficulty, module_ids
                          FROM papers ORDER BY id""").fetchall()
    conn.close()
    items = []
    for r in rows:
        d = dict(r)
        try:
            d["module_ids"] = json.loads(d.get("module_ids") or "[]")
        except Exception:
            d["module_ids"] = []
        items.append(d)
    return {"success": True, "data": {"total": len(items), "items": items}}


@router.get("/{paper_id}")
def get_paper(paper_id: str):
    conn = get_db()
    paper = conn.execute("SELECT * FROM papers WHERE id=?", (paper_id,)).fetchone()
    if not paper:
        conn.close()
        raise HTTPException(404, "paper not found")
    d = dict(paper)
    try:
        d["module_ids"] = json.loads(d.get("module_ids") or "[]")
    except Exception:
        d["module_ids"] = []
    try:
        qids = json.loads(d.get("question_ids") or "[]")
    except Exception:
        qids = []
    # 拉取题目（隐藏答案）
    if qids:
        placeholders = ",".join(["?"] * len(qids))
        rows = conn.execute(
            f"SELECT id,module_id,lesson_ids,kp_ids,type,stem,options,difficulty,bloom_level,status,source_refs,hints,test_cases FROM questions WHERE id IN ({placeholders}) AND status='published' ORDER BY id",
            qids
        ).fetchall()
        questions = []
        for r in rows:
            qd = dict(r)
            for k in ("lesson_ids", "kp_ids", "options", "source_refs", "hints", "test_cases"):
                try:
                    qd[k] = json.loads(qd.get(k) or "[]")
                except Exception:
                    qd[k] = []
            questions.append(qd)
        d["questions"] = questions
    else:
        d["questions"] = []
    conn.close()
    return {"success": True, "data": d}
