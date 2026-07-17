"""RAG 智能问答（BM25 降级方案 + LLM 可选）"""
import json
import re
import sqlite3
from typing import List, Dict, Any
from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel

router = APIRouter()


def get_db():
    from database import get_db as _g
    return _g()


# ===== 简易 BM25 实现 =====
def tokenize(text: str) -> List[str]:
    """中英混合简易分词：英文按词，中文按字 + 2-gram"""
    text = (text or "").lower()
    tokens = []
    # 英文/数字串
    for m in re.finditer(r"[a-z0-9]+", text):
        tokens.append(m.group(0))
    # 中文：单字 + 2-gram
    zh_chars = re.findall(r"[\u4e00-\u9fa5]", text)
    tokens.extend(zh_chars)
    for i in range(len(zh_chars) - 1):
        tokens.append(zh_chars[i] + zh_chars[i+1])
    return tokens


class BM25:
    def __init__(self, docs: List[str], k1=1.5, b=0.75):
        self.k1 = k1
        self.b = b
        self.docs = docs
        self.doc_tokens = [tokenize(d) for d in docs]
        self.doc_lens = [len(t) for t in self.doc_tokens]
        self.avg_dl = sum(self.doc_lens) / max(1, len(self.doc_lens))
        self.df: Dict[str, int] = {}
        self.tf: List[Dict[str, int]] = []
        for tokens in self.doc_tokens:
            tf = {}
            for t in tokens:
                tf[t] = tf.get(t, 0) + 1
            self.tf.append(tf)
            for t in set(tokens):
                self.df[t] = self.df.get(t, 0) + 1
        self.N = len(docs)

    def score(self, query: str, doc_idx: int) -> float:
        q_tokens = tokenize(query)
        score = 0.0
        dl = self.doc_lens[doc_idx]
        tf = self.tf[doc_idx]
        for t in q_tokens:
            if t not in tf:
                continue
            f = tf[t]
            n = self.df.get(t, 0)
            idf = max(0, (self.N - n + 0.5) / (n + 0.5))
            num = f * (self.k1 + 1)
            den = f + self.k1 * (1 - self.b + self.b * dl / max(1, self.avg_dl))
            score += idf * (num / den)
        return score

    def topk(self, query: str, k=5) -> List[int]:
        scores = [(i, self.score(query, i)) for i in range(self.N)]
        scores.sort(key=lambda x: -x[1])
        return [i for i, s in scores if s > 0][:k]


# ===== API =====
class AskReq(BaseModel):
    question: str
    top_k: int = 5
    use_llm: bool = False  # 是否调用 LLM 二次润色


@router.get("/index/stats")
def index_stats():
    conn = get_db()
    d = {
        "documents": conn.execute("SELECT count(*) FROM rag_documents").fetchone()[0],
        "chunks": conn.execute("SELECT count(*) FROM rag_chunks").fetchone()[0],
        "lessons_published": conn.execute("SELECT count(*) FROM lessons WHERE status='published'").fetchone()[0],
        "glossary": conn.execute("SELECT count(*) FROM glossary").fetchone()[0],
    }
    conn.close()
    return {"success": True, "data": d}


@router.post("/index/rebuild")
def rebuild_index():
    """从已发布课程 / 术语 / 实验重建 RAG 索引"""
    conn = get_db()
    cur = conn.cursor()
    cur.execute("DELETE FROM rag_chunks")
    cur.execute("DELETE FROM rag_documents")

    # 1) 课程
    lessons = cur.execute(
        "SELECT id, module_id, title_zh, title_en, summary, sections, formulas, glossary, lesson_summary, common_mistakes, source_refs FROM lessons WHERE status='published'"
    ).fetchall()
    n_doc = 0
    for r in lessons:
        body_parts = [r["title_zh"], r["summary"]]
        for k in ("sections", "formulas", "glossary", "lesson_summary", "common_mistakes"):
            try:
                arr = json.loads(r[k] or "[]")
                if isinstance(arr, list):
                    for it in arr:
                        if isinstance(it, dict):
                            body_parts.append(" ".join(str(v) for v in it.values()))
                        else:
                            body_parts.append(str(it))
            except Exception:
                pass
        body = "\n".join(filter(None, body_parts))
        if not body.strip():
            continue
        cur.execute(
            """INSERT INTO rag_documents (id, doc_type, module_id, lesson_id, heading, content_type, title, body, source_refs)
               VALUES (?,?,?,?,?,?,?,?,?)""",
            (f"d-lesson-{r['id']}", "lesson", r["module_id"], r["id"], r["title_zh"], "text",
             r["title_zh"], body, r["source_refs"] or "[]")
        )
        cur.execute(
            "INSERT INTO rag_chunks (document_id, chunk_index, content) VALUES (?,?,?)",
            (f"d-lesson-{r['id']}", 0, body)
        )
        n_doc += 1

    # 2) 术语
    glossary = cur.execute("SELECT id, term_zh, term_en, module_id, definition_zh FROM glossary").fetchall()
    for g in glossary:
        body = f"{g['term_zh']}（{g['term_en']}）: {g['definition_zh']}"
        cur.execute(
            """INSERT INTO rag_documents (id, doc_type, module_id, heading, content_type, title, body)
               VALUES (?,?,?,?,?,?,?)""",
            (f"d-gloss-{g['id']}", "glossary", g["module_id"], g["term_zh"], "text",
             g["term_zh"], body)
        )
        cur.execute(
            "INSERT INTO rag_chunks (document_id, chunk_index, content) VALUES (?,?,?)",
            (f"d-gloss-{g['id']}", 0, body)
        )
        n_doc += 1

    # 3) 实验
    exps = cur.execute(
        "SELECT id, module_id, title_zh, background, dataset, expected_output, tags FROM experiments WHERE status='published'"
    ).fetchall()
    for e in exps:
        body = f"{e['title_zh']}\n{e['background']}\n数据集: {e['dataset']}\n预期: {e['expected_output']}"
        cur.execute(
            """INSERT INTO rag_documents (id, doc_type, module_id, heading, content_type, title, body)
               VALUES (?,?,?,?,?,?,?)""",
            (f"d-exp-{e['id']}", "experiment", e["module_id"], e["title_zh"], "text",
             e["title_zh"], body)
        )
        cur.execute(
            "INSERT INTO rag_chunks (document_id, chunk_index, content) VALUES (?,?,?)",
            (f"d-exp-{e['id']}", 0, body)
        )
        n_doc += 1

    conn.commit()
    conn.close()
    return {"success": True, "data": {"documents": n_doc, "message": "RAG 索引已重建"}}


@router.post("/ask")
def ask(req: AskReq):
    """RAG 检索：根据问题返回证据 + 答案（默认纯 BM25 检索）"""
    conn = get_db()
    chunks = conn.execute("SELECT c.id, c.document_id, c.content, d.module_id, d.lesson_id, d.heading, d.title, d.doc_type FROM rag_chunks c JOIN rag_documents d ON c.document_id=d.id").fetchall()
    if not chunks:
        conn.close()
        return {"success": True, "data": {
            "answer": "知识库暂未索引，请先调用 POST /api/rag/index/rebuild 或提交更多已发布课程。",
            "evidence": [],
            "used_llm": False,
        }}
    docs = [c["content"] for c in chunks]
    bm = BM25(docs)
    top_idx = bm.topk(req.question, k=min(req.top_k, 10))
    evidence = []
    for i in top_idx:
        c = chunks[i]
        score = bm.score(req.question, i)
        evidence.append({
            "chunk_id": c["id"],
            "document_id": c["document_id"],
            "module_id": c["module_id"],
            "lesson_id": c["lesson_id"],
            "title": c["title"],
            "heading": c["heading"],
            "doc_type": c["doc_type"],
            "content": c["content"][:300],
            "score": round(score, 3),
        })
    if not evidence:
        answer = "知识库中暂未找到与该问题相关的依据。建议：\n1) 切换关键词再次提问\n2) 先到学习路径完成对应模块\n3) 提交黄金问答供我们补充"
    else:
        # 拼接证据
        e_txt = "\n\n---\n".join([f"【{e['title']}】\n{e['content']}" for e in evidence])
        answer = f"根据平台知识库（{len(evidence)} 条相关依据）：\n\n{e_txt}\n\n如需进一步解释，请打开对应课程。"
    used_llm = False
    if req.use_llm and evidence:
        # 调用用户配置的 LLM 二次润色（可选）
        try:
            from services.ai_service import chat
            sys_prompt = "你是数据挖掘课程助教。根据给定的课程内容回答学生问题；如依据不足，明确说明。"
            user_prompt = f"问题：{req.question}\n\n课程内容：\n{e_txt}\n\n请用中文简洁回答（200 字内），并保留关键术语。"
            llm_ans = chat(sys_prompt, user_prompt, max_tokens=512)
            if llm_ans:
                answer = llm_ans
                used_llm = True
        except Exception as ex:
            answer += f"\n\n（LLM 润色失败：{ex}）"
    conn.close()
    return {"success": True, "data": {
        "answer": answer,
        "evidence": evidence,
        "used_llm": used_llm,
    }}
