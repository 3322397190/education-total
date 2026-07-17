"""题库 API：列表（隐藏答案）、提交、参数化生成"""
import json
import random
import re
import time
from typing import List, Optional, Dict, Any
from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel

router = APIRouter()


def get_db():
    from database import get_db as _g
    return _g()


# 通用：拉取题目（隐藏答案/解析）
SAFE_FIELDS = (
    "id, module_id, lesson_ids, kp_ids, type, stem, options, "
    "difficulty, bloom_level, status, source_refs, hints, test_cases"
)


def safe_question(q):
    d = dict(q)
    # 移除敏感字段
    d.pop("correct_answer", None)
    d.pop("explanation", None)
    d.pop("option_explanations", None)
    d.pop("step_by_step_solution", None)
    d.pop("common_mistakes", None)
    d.pop("starter_code", None)
    d.pop("reference_solution", None)
    for k in ("lesson_ids", "kp_ids", "options", "source_refs", "hints", "test_cases"):
        try:
            d[k] = json.loads(d.get(k) or "[]")
        except Exception:
            d[k] = []
    return d


@router.get("/questions")
def list_questions(module_id: Optional[str] = None, type: Optional[str] = None,
                   limit: int = Query(20, le=100), offset: int = 0):
    """学生做题：隐藏答案"""
    conn = get_db()
    sql = f"SELECT {SAFE_FIELDS} FROM questions WHERE status='published'"
    params = []
    if module_id:
        sql += " AND module_id=?"
        params.append(module_id)
    if type:
        sql += " AND type=?"
        params.append(type)
    sql += f" ORDER BY id LIMIT {limit} OFFSET {offset}"
    rows = conn.execute(sql, params).fetchall()
    conn.close()
    return {"success": True, "data": {
        "total": len(rows),
        "items": [safe_question(r) for r in rows],
    }}


@router.get("/questions/{qid}")
def get_question(qid: str, reveal: bool = False):
    conn = get_db()
    row = conn.execute(f"SELECT * FROM questions WHERE id=?", (qid,)).fetchone()
    conn.close()
    if not row:
        raise HTTPException(404, "question not found")
    if not reveal:
        return {"success": True, "data": safe_question(row)}
    d = dict(row)
    for k in ("lesson_ids", "kp_ids", "options", "source_refs", "hints",
              "test_cases", "common_mistakes", "step_by_step_solution"):
        try:
            d[k] = json.loads(d.get(k) or "[]")
        except Exception:
            d[k] = []
    try:
        d["option_explanations"] = json.loads(d.get("option_explanations") or "{}")
    except Exception:
        d["option_explanations"] = {}
    return {"success": True, "data": d}


class CheckReq(BaseModel):
    user_id: int
    answers: Dict[str, Any]  # {question_id: answer}


@router.post("/check")
def check_answers(req: CheckReq):
    """批量判题：学生提交后调用，返回每题对错+解析+知识点掌握度更新"""
    conn = get_db()
    cur = conn.cursor()
    results = []
    for qid, ans in req.answers.items():
        row = cur.execute("SELECT * FROM questions WHERE id=?", (qid,)).fetchone()
        if not row:
            results.append({"question_id": qid, "found": False})
            continue
        d = dict(row)
        # 判题
        is_correct = _grade(d, ans)
        try:
            kp_ids = json.loads(d.get("kp_ids") or "[]")
        except Exception:
            kp_ids = []
        # 写 attempts
        cur.execute(
            """INSERT INTO user_question_attempts
               (user_id, question_id, user_answer, is_correct, kp_ids)
               VALUES (?,?,?,?,?)""",
            (req.user_id, qid, json.dumps(ans, ensure_ascii=False), 1 if is_correct else 0,
             json.dumps(kp_ids, ensure_ascii=False))
        )
        # 更新掌握度
        for kp in kp_ids:
            cur.execute("SELECT * FROM user_kp_mastery WHERE user_id=? AND kp_id=?",
                        (req.user_id, kp)).fetchone()
            r2 = cur.execute("SELECT * FROM user_kp_mastery WHERE user_id=? AND kp_id=?",
                              (req.user_id, kp)).fetchone()
            if r2:
                new_att = (r2["attempts"] or 0) + 1
                new_cor = (r2["correct"] or 0) + (1 if is_correct else 0)
                # 滑动平均
                new_mastery = round(0.7 * r2["mastery"] + 0.3 * (1.0 if is_correct else 0.0), 3)
                cur.execute("""UPDATE user_kp_mastery
                               SET attempts=?, correct=?, mastery=?, last_attempt_at=CURRENT_TIMESTAMP
                               WHERE id=?""",
                            (new_att, new_cor, new_mastery, r2["id"]))
            else:
                mastery = 1.0 if is_correct else 0.0
                cur.execute("""INSERT INTO user_kp_mastery
                               (user_id, kp_id, mastery, attempts, correct, last_attempt_at)
                               VALUES (?,?,?,?,?,CURRENT_TIMESTAMP)""",
                            (req.user_id, kp, mastery, 1, 1 if is_correct else 0))
        # 写错题本
        if not is_correct:
            try:
                options = json.loads(d.get("options") or "[]")
            except Exception:
                options = []
            # 判断是否未作答
            is_unanswered = not ans or (isinstance(ans, str) and not ans.strip()) or (isinstance(ans, list) and len(ans) == 0)
            error_type = "未作答" if is_unanswered else _classify_error(d, ans)
            user_answer_str = "未作答" if is_unanswered else str(ans)
            err_payload = {
                "question": d["stem"],
                "options": options,
                "type": d["type"],
                "question_type": d["type"],
                "module_id": d["module_id"],
                "analysis": d.get("explanation", ""),
            }
            cur.execute(
                """INSERT INTO error_questions
                   (user_id, question_data, user_answer, correct_answer, error_type, knowledge_tag)
                   VALUES (?,?,?,?,?,?)""",
                (req.user_id, json.dumps(err_payload, ensure_ascii=False),
                 user_answer_str, d["correct_answer"],
                 error_type, d["module_id"])
            )
        results.append({
            "question_id": qid,
            "is_correct": is_correct,
            "correct_answer": d["correct_answer"],
            "explanation": d["explanation"],
            "kp_ids": kp_ids,
        })
    conn.commit()
    correct_count = sum(1 for r in results if r.get("is_correct"))
    conn.close()
    return {"success": True, "data": {
        "total": len(results),
        "correct": correct_count,
        "accuracy": round(correct_count / max(1, len(results)), 3),
        "results": results,
    }}


def _grade(q, ans) -> bool:
    """通用判题"""
    t = q["type"]
    correct = (q["correct_answer"] or "").strip()
    if isinstance(ans, list):
        user = ",".join(sorted(str(x) for x in ans))
    else:
        user = str(ans).strip()
    if t in ("single_choice", "true_false"):
        return user.upper() == correct.upper()
    if t == "multiple_choice":
        return user.upper().replace(" ", "") == correct.upper().replace(" ", "")
    if t in ("fill_blank",):
        # 简答/填空：去除空格、标点后匹配（容错）
        norm = lambda s: re.sub(r"[\s\W_]+", "", str(s)).lower()
        if "||" in correct:  # 多个可接受答案
            accepts = [norm(a) for a in correct.split("||")]
            return norm(user) in accepts
        return norm(user) == norm(correct)
    if t in ("short_answer", "calculation", "case_analysis"):
        # 简答/案例：要求 must_mention（这里简化：用关键词匹配）
        try:
            exp = (q.get("explanation") or "").lower()
        except Exception:
            exp = ""
        if not exp:
            return False
        keys = re.findall(r"[\u4e00-\u9fa5]{2,}", q.get("explanation") or "")
        keys = [k for k in keys if len(k) <= 6][:5]
        if not keys:
            return False
        return all(k in (q.get("stem") or "") + (user or "") for k in keys[:2])
    if t == "coding":
        # 编程：用关键词匹配
        code = (q.get("reference_solution") or "")
        if not code:
            return False
        keys = [k for k in re.split(r"\W+", code) if len(k) > 3][:5]
        return all(k in user for k in keys[:3])
    return user == correct


def _classify_error(q, ans) -> str:
    """粗分类：概念混淆/计算错误/格式错误/其他"""
    t = q["type"]
    if t in ("fill_blank",):
        return "格式/单位"
    if t in ("calculation",):
        return "计算错误"
    if t in ("coding",):
        return "代码逻辑"
    if t in ("single_choice", "multiple_choice", "true_false"):
        return "概念混淆"
    return "其他"


# ============ 参数化题目生成器 ============
# 20 个，覆盖统计、距离、标准化、混淆矩阵、熵、Gini、回归误差、支持度、置信度、Lift、K-means SSE、轮廓系数、DBSCAN 判断
@router.get("/generator/mean")
def gen_mean(seed: int = 0, n: int = 5):
    rng = random.Random(seed)
    xs = [rng.randint(1, 20) for _ in range(n)]
    return {"success": True, "data": {
        "stem": f"计算数列 {xs} 的算术平均数。",
        "options": [
            f"{sum(xs)/n:.2f}",
            f"{sum(xs)/n + 1:.2f}",
            f"{sum(xs)/n - 1:.2f}",
            f"{max(xs):.2f}",
        ],
        "correct_answer": f"{sum(xs)/n:.2f}",
        "explanation": f"均值 = 求和 / 个数 = {sum(xs)} / {n} = {sum(xs)/n:.2f}",
        "difficulty": 1, "bloom_level": "apply",
    }}


@router.get("/generator/std")
def gen_std(seed: int = 0, n: int = 5):
    rng = random.Random(seed)
    xs = [rng.randint(1, 20) for _ in range(n)]
    m = sum(xs) / n
    var = sum((x - m) ** 2 for x in xs) / n
    std = var ** 0.5
    return {"success": True, "data": {
        "stem": f"计算数列 {xs} 的总体标准差（保留 2 位小数）。",
        "options": [f"{std:.2f}", f"{var:.2f}", f"{m:.2f}", f"{max(xs):.2f}"],
        "correct_answer": f"{std:.2f}",
        "explanation": f"σ = sqrt(Σ(x-μ)² / n) = {var:.3f}^0.5 = {std:.2f}",
        "difficulty": 2, "bloom_level": "apply",
    }}


@router.get("/generator/euclidean")
def gen_euclidean(seed: int = 0):
    rng = random.Random(seed)
    a = [rng.randint(0, 10) for _ in range(3)]
    b = [rng.randint(0, 10) for _ in range(3)]
    d2 = sum((x - y) ** 2 for x, y in zip(a, b))
    d = round(d2 ** 0.5, 3)
    return {"success": True, "data": {
        "stem": f"计算 A={a} 与 B={b} 的欧氏距离（保留 2 位小数）。",
        "options": [f"{d:.2f}", f"{d+1:.2f}", f"{d2:.2f}", f"{sum(abs(x-y) for x,y in zip(a,b))}"],
        "correct_answer": f"{d:.2f}",
        "explanation": f"d = sqrt(Σ(a-b)²) = sqrt({d2}) = {d:.2f}",
        "difficulty": 2, "bloom_level": "apply",
    }}


@router.get("/generator/manhattan")
def gen_manhattan(seed: int = 0):
    rng = random.Random(seed)
    a = [rng.randint(0, 10) for _ in range(3)]
    b = [rng.randint(0, 10) for _ in range(3)]
    d = sum(abs(x - y) for x, y in zip(a, b))
    return {"success": True, "data": {
        "stem": f"计算 A={a} 与 B={b} 的曼哈顿距离。",
        "options": [str(d), str(d + 1), str(d - 1), str(d * 2)],
        "correct_answer": str(d),
        "explanation": f"d = Σ|a-b| = {d}",
        "difficulty": 2, "bloom_level": "apply",
    }}


@router.get("/generator/minmax")
def gen_minmax(seed: int = 0):
    rng = random.Random(seed)
    xs = [rng.uniform(0, 100) for _ in range(rng.randint(4, 6))]
    new = rng.choice(xs)
    scaled = (new - min(xs)) / (max(xs) - min(xs))
    return {"success": True, "data": {
        "stem": f"对数列 {['%.1f'%x for x in xs]} 做 Min-Max 缩放到 [0,1]，求 {new:.1f} 缩放后的值（保留 3 位小数）。",
        "options": [f"{scaled:.3f}", f"{(new-min(xs))/(max(xs)-min(xs)+1):.3f}", f"{new:.3f}", "1.000"],
        "correct_answer": f"{scaled:.3f}",
        "explanation": f"x' = (x-min)/(max-min) = ({new:.2f}-{min(xs):.2f})/({max(xs):.2f}-{min(xs):.2f}) = {scaled:.3f}",
        "difficulty": 2, "bloom_level": "apply",
    }}


@router.get("/generator/zscore")
def gen_zscore(seed: int = 0):
    rng = random.Random(seed)
    xs = [rng.randint(0, 50) for _ in range(rng.randint(5, 8))]
    m = sum(xs) / len(xs)
    var = sum((x - m) ** 2 for x in xs) / len(xs)
    std = var ** 0.5
    x = rng.choice(xs)
    z = round((x - m) / std, 3) if std else 0
    return {"success": True, "data": {
        "stem": f"数列 {xs} 的均值为 {m:.2f}，标准差为 {std:.2f}。{x} 的 Z-score 是（保留 2 位小数）？",
        "options": [f"{z:.2f}", f"{(x-m):.2f}", f"{std:.2f}", f"{m:.2f}"],
        "correct_answer": f"{z:.2f}",
        "explanation": f"Z = (x - μ) / σ = ({x} - {m:.2f}) / {std:.2f} = {z:.2f}",
        "difficulty": 2, "bloom_level": "apply",
    }}


@router.get("/generator/confusion")
def gen_confusion(seed: int = 0):
    rng = random.Random(seed)
    tp = rng.randint(10, 90)
    fn = rng.randint(1, 20)
    fp = rng.randint(1, 20)
    tn = rng.randint(10, 90)
    n = tp + fn + fp + tn
    acc = round((tp + tn) / n, 3)
    return {"success": True, "data": {
        "stem": f"二分类混淆矩阵：TP={tp} FN={fn} FP={fp} TN={tn}。计算 Accuracy。",
        "options": [f"{acc:.3f}", f"{tp/n:.3f}", f"{tn/n:.3f}", f"{(tp+fn)/n:.3f}"],
        "correct_answer": f"{acc:.3f}",
        "explanation": f"Accuracy = (TP+TN)/N = ({tp}+{tn})/{n} = {acc:.3f}",
        "difficulty": 2, "bloom_level": "apply",
    }}


@router.get("/generator/precision")
def gen_precision(seed: int = 0):
    rng = random.Random(seed)
    tp = rng.randint(10, 90)
    fn = rng.randint(1, 20)
    fp = rng.randint(1, 20)
    tn = rng.randint(10, 90)
    p = round(tp / (tp + fp), 3)
    r = round(tp / (tp + fn), 3)
    f1 = round(2 * p * r / (p + r), 3) if (p + r) else 0
    return {"success": True, "data": {
        "stem": f"TP={tp} FP={fp} FN={fn} TN={tn}。计算 Precision。",
        "options": [f"{p:.3f}", f"{r:.3f}", f"{f1:.3f}", f"{tp/(tp+fp+fn+tn):.3f}"],
        "correct_answer": f"{p:.3f}",
        "explanation": f"Precision = TP / (TP+FP) = {tp}/({tp}+{fp}) = {p:.3f}",
        "difficulty": 2, "bloom_level": "apply",
    }}


@router.get("/generator/f1")
def gen_f1(seed: int = 0):
    rng = random.Random(seed)
    tp = rng.randint(10, 90)
    fn = rng.randint(1, 20)
    fp = rng.randint(1, 20)
    p = tp / (tp + fp)
    r = tp / (tp + fn)
    f1 = round(2 * p * r / (p + r), 3)
    return {"success": True, "data": {
        "stem": f"TP={tp} FP={fp} FN={fn}。计算 F1 值。",
        "options": [f"{f1:.3f}", f"{(p+r)/2:.3f}", f"{p:.3f}", f"{r:.3f}"],
        "correct_answer": f"{f1:.3f}",
        "explanation": f"F1 = 2PR/(P+R) = {f1}",
        "difficulty": 3, "bloom_level": "apply",
    }}


@router.get("/generator/entropy")
def gen_entropy(seed: int = 0):
    rng = random.Random(seed)
    n = rng.randint(2, 4)
    p = [round(rng.random(), 2) for _ in range(n)]
    s = sum(p)
    p = [pi / s for pi in p]
    H = -sum(pi * (0 if pi == 0 else __import__('math').log2(pi)) for pi in p)
    return {"success": True, "data": {
        "stem": f"概率分布 P = {['%.2f'%pi for pi in p]}。计算信息熵 H（bit，保留 2 位小数）。",
        "options": [f"{H:.2f}", f"{H+0.5:.2f}", f"{sum(p):.2f}", f"{n}"],
        "correct_answer": f"{H:.2f}",
        "explanation": f"H = -Σp log2 p = {H:.2f} bit",
        "difficulty": 3, "bloom_level": "apply",
    }}


@router.get("/generator/gini")
def gen_gini(seed: int = 0):
    rng = random.Random(seed)
    n = rng.randint(2, 4)
    p = [round(rng.random(), 2) for _ in range(n)]
    s = sum(p)
    p = [pi / s for pi in p]
    gini = 1 - sum(pi ** 2 for pi in p)
    return {"success": True, "data": {
        "stem": f"概率分布 P = {['%.2f'%pi for pi in p]}。计算 Gini 指数。",
        "options": [f"{gini:.3f}", f"{1-gini:.3f}", f"{sum(p):.3f}", f"{n}"],
        "correct_answer": f"{gini:.3f}",
        "explanation": f"Gini = 1 - Σp² = {gini:.3f}",
        "difficulty": 3, "bloom_level": "apply",
    }}


@router.get("/generator/ig")
def gen_info_gain(seed: int = 0):
    """信息增益：父熵 - 子加权熵"""
    rng = random.Random(seed)
    p_parent = [round(rng.random(), 2) for _ in range(2)]
    s = sum(p_parent)
    p_parent = [pi / s for pi in p_parent]
    parent = -sum(pi * __import__('math').log2(pi) for pi in p_parent if pi)
    # 子集：分成两个
    c1 = [round(rng.random(), 2) for _ in range(2)]
    s1 = sum(c1)
    c1 = [ci / s1 for ci in c1]
    c1_n = rng.randint(2, 8)
    c1_h = -sum(ci * __import__('math').log2(ci) for ci in c1 if ci)
    c2 = [round(rng.random(), 2) for _ in range(2)]
    s2 = sum(c2)
    c2 = [ci / s2 for ci in c2]
    c2_n = rng.randint(2, 8)
    c2_h = -sum(ci * __import__('math').log2(ci) for ci in c2 if ci)
    total = c1_n + c2_n
    children = (c1_n / total) * c1_h + (c2_n / total) * c2_h
    ig = parent - children
    return {"success": True, "data": {
        "stem": f"父节点熵 = {parent:.3f}，分裂为两个子节点（n1={c1_n}, H1={c1_h:.3f}; n2={c2_n}, H2={c2_h:.3f}）。信息增益是？",
        "options": [f"{ig:.3f}", f"{parent:.3f}", f"{children:.3f}", f"{parent+children:.3f}"],
        "correct_answer": f"{ig:.3f}",
        "explanation": f"IG = H(parent) - [n1/(n1+n2)·H1 + n2/(n1+n2)·H2] = {ig:.3f}",
        "difficulty": 4, "bloom_level": "apply",
    }}


@router.get("/generator/mse")
def gen_mse(seed: int = 0):
    rng = random.Random(seed)
    y = [rng.uniform(0, 10) for _ in range(rng.randint(4, 6))]
    yhat = [yi + rng.uniform(-2, 2) for yi in y]
    mse = sum((a - b) ** 2 for a, b in zip(y, yhat)) / len(y)
    return {"success": True, "data": {
        "stem": f"真实值 y = {['%.2f'%v for v in y]}，预测 y_hat = {['%.2f'%v for v in yhat]}。计算 MSE。",
        "options": [f"{mse:.3f}", f"{mse**0.5:.3f}", f"{sum(y)/len(y):.3f}", f"{sum(abs(a-b) for a,b in zip(y,yhat))/len(y):.3f}"],
        "correct_answer": f"{mse:.3f}",
        "explanation": f"MSE = (1/n)Σ(y-yhat)² = {mse:.3f}",
        "difficulty": 2, "bloom_level": "apply",
    }}


@router.get("/generator/r2")
def gen_r2(seed: int = 0):
    rng = random.Random(seed)
    y = [rng.uniform(0, 10) for _ in range(rng.randint(4, 6))]
    yhat = [yi + rng.uniform(-2, 2) for yi in y]
    mean_y = sum(y) / len(y)
    ss_res = sum((a - b) ** 2 for a, b in zip(y, yhat))
    ss_tot = sum((yi - mean_y) ** 2 for yi in y)
    r2 = 1 - ss_res / ss_tot if ss_tot else 0
    return {"success": True, "data": {
        "stem": f"y={['%.2f'%v for v in y]}，yhat={['%.2f'%v for v in yhat]}。计算 R²（保留 3 位小数）。",
        "options": [f"{r2:.3f}", f"{1-r2:.3f}", f"{ss_res:.3f}", f"{ss_tot:.3f}"],
        "correct_answer": f"{r2:.3f}",
        "explanation": f"R² = 1 - SS_res/SS_tot = {r2:.3f}",
        "difficulty": 3, "bloom_level": "apply",
    }}


@router.get("/generator/support")
def gen_support(seed: int = 0):
    rng = random.Random(seed)
    n_total = rng.randint(50, 200)
    freq = rng.randint(5, n_total // 2)
    sup = round(freq / n_total, 3)
    return {"success": True, "data": {
        "stem": f"共 {n_total} 个事务，项集 X 出现在 {freq} 个事务中。X 的支持度是？",
        "options": [f"{sup:.3f}", f"{freq}", f"{n_total - freq}", f"{freq / n_total * 100:.3f}"],
        "correct_answer": f"{sup:.3f}",
        "explanation": f"Support = freq(X) / N = {freq}/{n_total} = {sup:.3f}",
        "difficulty": 2, "bloom_level": "apply",
    }}


@router.get("/generator/confidence")
def gen_confidence(seed: int = 0):
    rng = random.Random(seed)
    n_total = rng.randint(50, 200)
    x_count = rng.randint(20, n_total // 2)
    xy_count = rng.randint(5, x_count)
    conf = round(xy_count / x_count, 3)
    return {"success": True, "data": {
        "stem": f"项集 X 出现 {x_count} 次，X∪Y 出现 {xy_count} 次。规则 X→Y 的置信度是？",
        "options": [f"{conf:.3f}", f"{xy_count / n_total:.3f}", f"{x_count / n_total:.3f}", f"{(x_count+xy_count)/n_total:.3f}"],
        "correct_answer": f"{conf:.3f}",
        "explanation": f"Confidence = freq(X∪Y) / freq(X) = {xy_count}/{x_count} = {conf:.3f}",
        "difficulty": 2, "bloom_level": "apply",
    }}


@router.get("/generator/lift")
def gen_lift(seed: int = 0):
    rng = random.Random(seed)
    n_total = rng.randint(50, 200)
    x_count = rng.randint(20, n_total // 2)
    y_count = rng.randint(20, n_total // 2)
    xy_count = rng.randint(5, min(x_count, y_count))
    supp_xy = xy_count / n_total
    lift = round(supp_xy / ((x_count / n_total) * (y_count / n_total)), 3)
    return {"success": True, "data": {
        "stem": f"X 出现 {x_count} 次，Y 出现 {y_count} 次，X∪Y 出现 {xy_count} 次（共 {n_total} 笔）。Lift 是？",
        "options": [f"{lift:.3f}", f"{supp_xy:.3f}", f"{xy_count/x_count:.3f}", f"{xy_count/y_count:.3f}"],
        "correct_answer": f"{lift:.3f}",
        "explanation": f"Lift = P(XY)/(P(X)P(Y)) = {lift:.3f}",
        "difficulty": 3, "bloom_level": "apply",
    }}


@router.get("/generator/kmeans-sse")
def gen_kmeans_sse(seed: int = 0):
    """K-means SSE = Σ |xi - μc|²"""
    rng = random.Random(seed)
    # 2 簇
    cluster = []
    for c in range(2):
        center = rng.uniform(0, 10)
        pts = [center + rng.uniform(-2, 2) for _ in range(rng.randint(3, 5))]
        cluster.append((center, pts))
    sse = sum(sum((p - c) ** 2 for p in pts) for c, pts in cluster)
    return {"success": True, "data": {
        "stem": f"K=2 聚类，质心 μ1={cluster[0][0]:.2f}，μ2={cluster[1][0]:.2f}，点集 1={['%.2f'%p for p in cluster[0][1]]}，点集 2={['%.2f'%p for p in cluster[1][1]]}。SSE 是？",
        "options": [f"{sse:.3f}", f"{sse/2:.3f}", f"{sse**0.5:.3f}", f"{sum(len(pts) for _,pts in cluster)}"],
        "correct_answer": f"{sse:.3f}",
        "explanation": f"SSE = Σ |xi - μc|² = {sse:.3f}",
        "difficulty": 3, "bloom_level": "apply",
    }}


@router.get("/generator/silhouette")
def gen_silhouette(seed: int = 0):
    """简化的轮廓系数：s = (b-a)/max(a,b)"""
    rng = random.Random(seed)
    a = rng.uniform(0.1, 0.5)  # 同簇平均距离
    b = rng.uniform(a + 0.1, a + 1.0)  # 最近簇平均距离
    s = (b - a) / max(a, b)
    return {"success": True, "data": {
        "stem": f"样本 i 到同簇平均距离 a={a:.3f}，到最近异簇平均距离 b={b:.3f}。轮廓系数 s 是？",
        "options": [f"{s:.3f}", f"{(a+b)/2:.3f}", f"{b-a:.3f}", f"{a/b:.3f}"],
        "correct_answer": f"{s:.3f}",
        "explanation": f"s = (b-a)/max(a,b) = {s:.3f}",
        "difficulty": 4, "bloom_level": "analyze",
    }}


@router.get("/generator/dbscan")
def gen_dbscan(seed: int = 0):
    """DBSCAN 点类型判断：核心/边界/噪声"""
    rng = random.Random(seed)
    eps = 0.5
    min_pts = 3
    # 在 (0,0) 周围生成 5 个点
    pts = [(rng.uniform(-0.3, 0.3), rng.uniform(-0.3, 0.3)) for _ in range(5)]
    # 偏远点
    far = (rng.uniform(2, 3), rng.uniform(2, 3))
    # 选测试点
    test = rng.choice(pts)
    # 数 eps 内点数
    cnt = sum(1 for p in pts if ((p[0]-test[0])**2 + (p[1]-test[1])**2) ** 0.5 < eps)
    is_core = cnt >= min_pts
    is_border = (not is_core) and any(((p[0]-test[0])**2 + (p[1]-test[1])**2) ** 0.5 < eps for p in pts)
    if is_core:
        kind = "核心点"
    elif is_border:
        kind = "边界点"
    else:
        kind = "噪声点"
    return {"success": True, "data": {
        "stem": f"DBSCAN 参数 eps={eps}, MinPts={min_pts}。样本 {test} 邻域内有 {cnt} 个邻居。该样本是？",
        "options": ["核心点", "边界点", "噪声点", "离群点"],
        "correct_answer": kind,
        "explanation": f"核心点要求邻域内 ≥ MinPts（{min_pts}）个邻居；本题有 {cnt} 个，{'≥' if is_core else '<'} {min_pts}，所以是「{kind}」",
        "difficulty": 3, "bloom_level": "analyze",
    }}


@router.get("/generator/list")
def list_generators():
    return {"success": True, "data": [
        "mean", "std", "euclidean", "manhattan", "minmax", "zscore",
        "confusion", "precision", "f1", "entropy", "gini", "ig",
        "mse", "r2", "support", "confidence", "lift",
        "kmeans-sse", "silhouette", "dbscan",
    ]}
