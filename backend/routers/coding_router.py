"""
编程实验室 v2 路由（Code Lab）

提供：
- GET  /api/coding/lessons              课程目录（按分类筛选）
- GET  /api/coding/lessons/{id}         课程详情（含所有 step）
- POST /api/coding/run                  在沙箱中执行单步代码（含自动评测）
- POST /api/coding/check-runtime        仅执行代码不做评测（用于"自由运行"）
- GET  /api/coding/progress/{lesson_id} 读取课程进度
- PUT  /api/coding/progress/{lesson_id} 更新课程进度
- POST /api/coding/summary/{lesson_id}  生成 / 追加学习总结
- GET  /api/coding/summaries            历史总结列表
"""
from fastapi import APIRouter, Depends, HTTPException, Body
from pydantic import BaseModel, Field
from typing import Optional, List, Dict, Any
from datetime import datetime
import json
import os

from auth import get_current_user
from schemas import APIResponse
from services import coding_lessons
from services.coding_sandbox import SandboxExecutor
from database import get_db

router = APIRouter()

# 数据集目录
DATASETS_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data", "datasets")

# 全局复用 executor（无状态，可并发）
_EXECUTOR = SandboxExecutor(timeout=15)


def _build_complete_answer(step: Dict[str, Any]) -> str:
    """把课程中的“补全片段”合并回初始代码，供编辑器直接应用和运行。"""
    starter = step.get("starterCode", "") or ""
    answer = step.get("referenceAnswer", "") or ""
    if not starter or not answer:
        return answer or starter

    answer_lines = [line for line in answer.splitlines() if line.strip()]
    starter_lines = starter.splitlines()
    placeholder_indexes = [i for i, line in enumerate(starter_lines) if "____" in line]

    if placeholder_indexes and len(placeholder_indexes) == len(answer_lines):
        for index, answer_line in zip(placeholder_indexes, answer_lines):
            starter_lines[index] = answer_line
        return "\n".join(starter_lines).rstrip() + "\n"

    # 有些步骤的参考答案就是初始代码中已经补好的若干行，此时保留完整上下文。
    starter_stripped = {line.strip() for line in starter_lines if line.strip()}
    if answer_lines and all(line.strip() in starter_stripped for line in answer_lines):
        return starter

    return answer


# ====== Request/Response Models ======
class RunStepRequest(BaseModel):
    lesson_id: str = Field(..., min_length=1)
    step_id: str = Field(..., min_length=1)
    code: str = Field(..., min_length=0)
    mode: str = Field(default="guided")  # guided / practice / challenge
    mode_lock: bool = False  # True 表示 challenge 模式（不进行评测，仅运行）
    hints_used: int = Field(default=0, ge=0)
    answer_viewed: bool = False


class ProgressRequest(BaseModel):
    current_step_id: str = ""
    mode: str = "guided"
    completed: bool = False
    code: Optional[str] = None
    hints_used: int = Field(default=0, ge=0)
    answer_viewed: bool = False


class SummaryRequest(BaseModel):
    lesson_id: str
    summary: Dict[str, Any]


# ====== Routes ======
@router.get("/lessons", response_model=APIResponse)
async def list_lessons(category: Optional[str] = None, current_user: dict = Depends(get_current_user)):
    """列出所有课程（按分类过滤）"""
    items = coding_lessons.list_lessons(category)
    # 对已实现的课程（status=ready），附带 lessonId
    # 对未实现的课程（status=planned），附带占位说明
    return APIResponse(data={"items": items, "total": len(items)})


@router.get("/lessons/{lesson_id}", response_model=APIResponse)
async def get_lesson_detail(lesson_id: str, current_user: dict = Depends(get_current_user)):
    """获取课程详情（含所有 step）"""
    lesson = coding_lessons.get_lesson(lesson_id)
    if not lesson:
        return APIResponse(code=404, message=f"未找到课程 {lesson_id}", data=None)
    # 课程目录只返回教学内容与挑战摘要，答案和评测规则必须按需获取或留在服务端。
    safe = dict(lesson)
    safe["steps"] = [
        {k: v for k, v in step.items() if k not in {"referenceAnswer", "evaluator"}}
        for step in lesson.get("steps", [])
    ]
    challenge = lesson.get("finalChallenge")
    safe["finalChallenge"] = (
        {k: v for k, v in challenge.items() if k not in {"referenceAnswer", "evaluator"}}
        if challenge else None
    )
    return APIResponse(data=safe)


@router.get("/lessons/{lesson_id}/step/{step_id}/answer", response_model=APIResponse)
async def get_step_answer(lesson_id: str, step_id: str, current_user: dict = Depends(get_current_user)):
    """获取某一步的参考答案（点击"查看答案"时调用）"""
    lesson = coding_lessons.get_lesson(lesson_id)
    if not lesson:
        return APIResponse(code=404, message=f"未找到课程 {lesson_id}", data=None)
    step = next((s for s in lesson.get("steps", []) if s["id"] == step_id), None)
    if not step:
        return APIResponse(code=404, message=f"未找到步骤 {step_id}", data=None)
    return APIResponse(data={
        "referenceAnswer": step.get("referenceAnswer", ""),
        "completeAnswer": _build_complete_answer(step),
        "hints": step.get("hints", []),
        "commonErrors": step.get("commonErrors", []),
        "task": step.get("task", ""),
        "explanation": step.get("explanation", ""),
    })


@router.get("/lessons/{lesson_id}/challenge", response_model=APIResponse)
async def get_lesson_challenge(lesson_id: str, current_user: dict = Depends(get_current_user)):
    """获取课程最终挑战任务"""
    lesson = coding_lessons.get_lesson(lesson_id)
    if not lesson:
        return APIResponse(code=404, message=f"未找到课程 {lesson_id}", data=None)
    challenge = lesson.get("finalChallenge")
    if not challenge:
        return APIResponse(code=404, message="该课程没有挑战任务", data=None)
    return APIResponse(data={
        k: v for k, v in challenge.items() if k not in {"referenceAnswer", "evaluator"}
    })


@router.post("/run", response_model=APIResponse)
async def run_step(req: RunStepRequest, current_user: dict = Depends(get_current_user)):
    """在沙箱中执行代码 + 自动评测 + 记录日志"""
    import traceback
    try:
        return await _do_run(req, current_user)
    except Exception as e:
        traceback.print_exc()
        return APIResponse(code=500, message=f"运行失败: {e}", data=None)


async def _do_run(req: RunStepRequest, current_user: dict):
    lesson = coding_lessons.get_lesson(req.lesson_id)
    if not lesson:
        return APIResponse(code=404, message=f"未找到课程 {req.lesson_id}", data=None)
    step = next((s for s in lesson.get("steps", []) if s["id"] == req.step_id), None)
    final_challenge = lesson.get("finalChallenge") or {}
    if not step and req.step_id in {"final-challenge", final_challenge.get("id")}:
        step = final_challenge or None

    # 1) 静态评测
    static_eval = {"passed": True, "score": 0, "feedback": ""}
    if step and not req.mode_lock:
        static_eval = coding_lessons.evaluate_step(req.code, step.get("evaluator", {}))
    elif step:
        static_eval = {"passed": True, "score": 0, "feedback": "challenge 模式不进行静态评测"}

    # 2) 沙箱执行
    sandbox_result = _EXECUTOR.run(req.code, dataset_dir=DATASETS_DIR)

    # 3) 合并结果：静态未通过则不进行运行后指标评测
    runtime_eval: Dict[str, Any] = {"passed": True, "score": 0, "feedback": "", "details": []}

    if static_eval["passed"] and step and not req.mode_lock:
        # 检查运行后约束（变量类型、形状、指标）
        runtime_eval = _post_runtime_check(req.code, sandbox_result, step.get("evaluator", {}))

    # 总分
    final_passed = static_eval["passed"] and runtime_eval["passed"] and sandbox_result["success"]
    final_score = 0
    if step:
        max_score = step.get("score", 10)
        if final_passed:
            final_score = max_score
            if req.answer_viewed:
                final_score = max(1, max_score // 2)
            feedback = "步骤通过！"
            if req.answer_viewed:
                feedback += "（查看过参考答案，本步骤按 50% 计分）"
        elif sandbox_result.get("error_message"):
            feedback = sandbox_result["error_message"]
        elif not static_eval["passed"]:
            feedback = static_eval["feedback"]
        else:
            feedback = runtime_eval.get("feedback") or "运行结果未通过自动评测"
    else:
        feedback = "未匹配到步骤"

    # 4) 写日志
    _log_step(current_user["id"], req, sandbox_result, final_passed, final_score, feedback)

    return APIResponse(data={
        "passed": final_passed,
        "score": final_score,
        "maxScore": step.get("score", 10) if step else 0,
        "feedback": feedback,
        "staticCheck": static_eval,
        "runtimeCheck": runtime_eval,
        "sandbox": {
            "success": sandbox_result["success"],
            "stdout": sandbox_result["stdout"],
            "stderr": sandbox_result["stderr"],
            "executionTime": sandbox_result["execution_time"],
            "errorType": sandbox_result.get("error_type"),
            "errorLine": sandbox_result.get("error_line"),
            "errorMessage": sandbox_result.get("error_message"),
        },
        "variables": sandbox_result["variables"],
        "dataframes": sandbox_result["dataframes"],
        "charts": sandbox_result["charts"],
    })


@router.post("/check-runtime", response_model=APIResponse)
async def check_runtime(req: RunStepRequest, current_user: dict = Depends(get_current_user)):
    """只执行代码不做评测（用于"自由运行"按钮）"""
    sandbox_result = _EXECUTOR.run(req.code, dataset_dir=DATASETS_DIR)
    _log_step(current_user["id"], req, sandbox_result, passed=False, score=0,
              feedback="free-run (no eval)")
    return APIResponse(data={
        "success": sandbox_result["success"],
        "stdout": sandbox_result["stdout"],
        "stderr": sandbox_result["stderr"],
        "executionTime": sandbox_result["execution_time"],
        "errorType": sandbox_result.get("error_type"),
        "errorLine": sandbox_result.get("error_line"),
        "errorMessage": sandbox_result.get("error_message"),
        "variables": sandbox_result["variables"],
        "dataframes": sandbox_result["dataframes"],
        "charts": sandbox_result["charts"],
    })


@router.get("/progress/{lesson_id}", response_model=APIResponse)
async def get_progress(lesson_id: str, current_user: dict = Depends(get_current_user)):
    """获取某课程的进度信息（当前步骤 / 已完成步骤 / 模式 / 上次代码）"""
    conn = get_db()
    row = conn.execute(
        "SELECT * FROM coding_lesson_progress WHERE user_id = ? AND lesson_id = ?",
        (current_user["id"], lesson_id),
    ).fetchone()
    step_logs = conn.execute(
        "SELECT step_id, mode, passed, score, hints_used, answer_viewed, attempts, error_type, user_code, created_at "
        "FROM coding_step_logs WHERE user_id = ? AND lesson_id = ? ORDER BY id ASC",
        (current_user["id"], lesson_id),
    ).fetchall()
    draft_rows = conn.execute(
        "SELECT step_id, user_code, hints_used, answer_viewed, updated_at "
        "FROM coding_code_drafts WHERE user_id = ? AND lesson_id = ?",
        (current_user["id"], lesson_id),
    ).fetchall()
    conn.close()

    progress = None
    if row:
        progress = dict(row)
    else:
        progress = {
            "lesson_id": lesson_id,
            "current_step_id": "",
            "current_mode": "guided",
            "started_at": None,
            "updated_at": None,
            "completed_at": None,
        }

    # 整理 step_logs：取每个 step 的最新一条
    latest_by_step: Dict[str, Dict[str, Any]] = {}
    step_status: Dict[str, Dict[str, Any]] = {}
    for log in step_logs:
        d = dict(log)
        step_status[d["step_id"]] = {
            "passed": bool(d.get("passed")),
            "score": d.get("score", 0),
            "hintsUsed": d.get("hints_used", 0),
            "answerViewed": bool(d.get("answer_viewed")),
            "attempts": d.get("attempts", 0),
            "errorType": d.get("error_type", ""),
            "lastCode": d.get("user_code", ""),
            "lastUpdated": d.get("created_at"),
        }
        latest_by_step[d["step_id"]] = d
    for draft in draft_rows:
        d = dict(draft)
        status = step_status.setdefault(d["step_id"], {
            "passed": False, "score": 0, "attempts": 0, "errorType": ""
        })
        status["lastCode"] = d.get("user_code", "")
        status["hintsUsed"] = d.get("hints_used", 0)
        status["answerViewed"] = bool(d.get("answer_viewed"))
        status["lastUpdated"] = d.get("updated_at")
    return APIResponse(data={
        "progress": progress,
        "stepStatus": step_status,
    })


@router.put("/progress/{lesson_id}", response_model=APIResponse)
async def update_progress(lesson_id: str, req: ProgressRequest, current_user: dict = Depends(get_current_user)):
    """更新课程进度（自动保存当前步骤 / 模式）"""
    user_id = current_user["id"]
    conn = get_db()
    row = conn.execute(
        "SELECT id FROM coding_lesson_progress WHERE user_id = ? AND lesson_id = ?",
        (user_id, lesson_id),
    ).fetchone()
    if row:
        conn.execute(
            "UPDATE coding_lesson_progress SET current_step_id = ?, current_mode = ?, "
            "updated_at = ?, completed_at = CASE WHEN ? = 1 THEN ? ELSE completed_at END "
            "WHERE id = ?",
            (req.current_step_id, req.mode, datetime.now().isoformat(),
             1 if req.completed else 0, datetime.now().isoformat(), row["id"]),
        )
    else:
        conn.execute(
            "INSERT INTO coding_lesson_progress (user_id, lesson_id, current_step_id, current_mode, started_at, updated_at, completed_at) "
            "VALUES (?, ?, ?, ?, ?, ?, ?)",
            (user_id, lesson_id, req.current_step_id, req.mode,
             datetime.now().isoformat(), datetime.now().isoformat(),
             datetime.now().isoformat() if req.completed else None),
        )
    if req.current_step_id and req.code is not None:
        conn.execute(
            "INSERT INTO coding_code_drafts "
            "(user_id, lesson_id, step_id, user_code, hints_used, answer_viewed, updated_at) "
            "VALUES (?, ?, ?, ?, ?, ?, ?) "
            "ON CONFLICT(user_id, lesson_id, step_id) DO UPDATE SET "
            "user_code = excluded.user_code, hints_used = excluded.hints_used, "
            "answer_viewed = excluded.answer_viewed, updated_at = excluded.updated_at",
            (user_id, lesson_id, req.current_step_id, req.code, req.hints_used,
             1 if req.answer_viewed else 0, datetime.now().isoformat()),
        )
    conn.commit()
    conn.close()
    return APIResponse(data={"saved": True, "current_step_id": req.current_step_id})


@router.delete("/progress/{lesson_id}", response_model=APIResponse)
async def reset_progress(lesson_id: str, current_user: dict = Depends(get_current_user)):
    """清空指定课程的步骤状态、运行记录和草稿。"""
    user_id = current_user["id"]
    conn = get_db()
    conn.execute(
        "DELETE FROM coding_lesson_progress WHERE user_id = ? AND lesson_id = ?",
        (user_id, lesson_id),
    )
    conn.execute(
        "DELETE FROM coding_code_drafts WHERE user_id = ? AND lesson_id = ?",
        (user_id, lesson_id),
    )
    conn.execute(
        "DELETE FROM coding_step_logs WHERE user_id = ? AND lesson_id = ?",
        (user_id, lesson_id),
    )
    conn.commit()
    conn.close()
    return APIResponse(data={"reset": True, "lesson_id": lesson_id})


@router.post("/summary/{lesson_id}", response_model=APIResponse)
async def save_summary(lesson_id: str, summary: Dict[str, Any] = Body(...),
                      current_user: dict = Depends(get_current_user)):
    """保存学习总结"""
    conn = get_db()
    conn.execute(
        "INSERT INTO coding_summaries (user_id, lesson_id, summary_json) VALUES (?, ?, ?)",
        (current_user["id"], lesson_id, json.dumps(summary, ensure_ascii=False)),
    )
    conn.commit()
    conn.close()
    return APIResponse(data={"saved": True})


@router.get("/summaries", response_model=APIResponse)
async def list_summaries(lesson_id: Optional[str] = None, limit: int = 10,
                        current_user: dict = Depends(get_current_user)):
    """列出历史学习总结"""
    conn = get_db()
    if lesson_id:
        rows = conn.execute(
            "SELECT * FROM coding_summaries WHERE user_id = ? AND lesson_id = ? ORDER BY id DESC LIMIT ?",
            (current_user["id"], lesson_id, limit),
        ).fetchall()
    else:
        rows = conn.execute(
            "SELECT * FROM coding_summaries WHERE user_id = ? ORDER BY id DESC LIMIT ?",
            (current_user["id"], limit),
        ).fetchall()
    conn.close()
    items = []
    for r in rows:
        d = dict(r)
        try:
            d["summary"] = json.loads(d["summary_json"])
        except Exception:
            d["summary"] = {}
        d.pop("summary_json", None)
        items.append(d)
    return APIResponse(data={"items": items, "total": len(items)})


@router.get("/errors", response_model=APIResponse)
async def list_my_errors(lesson_id: Optional[str] = None, limit: int = 50,
                        current_user: dict = Depends(get_current_user)):
    """查询错题（本用户在 coding_step_logs 中 passed=0 的记录）"""
    conn = get_db()
    if lesson_id:
        rows = conn.execute(
            "SELECT * FROM coding_step_logs WHERE user_id = ? AND lesson_id = ? AND passed = 0 "
            "ORDER BY id DESC LIMIT ?",
            (current_user["id"], lesson_id, limit),
        ).fetchall()
    else:
        rows = conn.execute(
            "SELECT * FROM coding_step_logs WHERE user_id = ? AND passed = 0 ORDER BY id DESC LIMIT ?",
            (current_user["id"], limit),
        ).fetchall()
    conn.close()
    items = [dict(r) for r in rows]
    return APIResponse(data={"items": items, "total": len(items)})


# ====== 内部工具 ======
def _log_step(user_id: int, req: RunStepRequest, sandbox_result: Dict, passed: bool, score: int, feedback: str):
    """把执行 + 评测结果写入 coding_step_logs。"""
    conn = get_db()
    # 累计 attempts
    last = conn.execute(
        "SELECT attempts, hints_used, answer_viewed FROM coding_step_logs "
        "WHERE user_id = ? AND lesson_id = ? AND step_id = ? "
        "ORDER BY id DESC LIMIT 1",
        (user_id, req.lesson_id, req.step_id),
    ).fetchone()
    last_attempts = (last["attempts"] if last else 0) or 0
    conn.execute(
        "INSERT INTO coding_step_logs (user_id, lesson_id, step_id, mode, user_code, "
        "passed, score, error_type, error_message, hints_used, answer_viewed, attempts, execution_time) "
        "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
        (user_id, req.lesson_id, req.step_id, req.mode, req.code,
         1 if passed else 0, score,
         sandbox_result.get("error_type") or "",
         (feedback or "")[:500],
         max(req.hints_used, (last["hints_used"] if last else 0) or 0),
         1 if req.answer_viewed or (last and last["answer_viewed"]) else 0,
         last_attempts + 1,
         sandbox_result.get("execution_time", 0.0)),
    )
    conn.commit()
    conn.close()


def _post_runtime_check(code: str, sandbox_result: Dict, evaluator: Dict) -> Dict[str, Any]:
    """运行后的检查（基于沙箱捕获的变量 + 输出）"""
    result = {"passed": True, "score": 0, "feedback": "", "details": []}

    # a) 必须成功执行
    if not sandbox_result["success"]:
        result["passed"] = False
        result["feedback"] = sandbox_result.get("error_message") or "代码运行失败"
        return result

    # b) 期望变量类型
    var_types = evaluator.get("variableTypes", {})
    variables_by_name = {v["name"]: v for v in sandbox_result["variables"]}
    for var, expected_type in var_types.items():
        v = variables_by_name.get(var)
        if not v:
            result["details"].append({"type": "variable_missing", "variable": var, "ok": False})
            result["passed"] = False
            continue
        if v["type"] != expected_type:
            result["details"].append({
                "type": "variable_type", "variable": var,
                "expected": expected_type, "actual": v["type"], "ok": False,
            })
            result["passed"] = False
        else:
            result["details"].append({"type": "variable_type", "variable": var, "ok": True})

    # c) 期望数值（变量需要落在某个区间）
    expected_numeric = evaluator.get("expectedVariableNumeric", {})
    for var, spec in expected_numeric.items():
        v = variables_by_name.get(var)
        if not v or "sample" not in v:
            result["details"].append({"type": "variable_missing", "variable": var, "ok": False})
            result["passed"] = False
            continue
        # 尝试取数值
        sample = v["sample"]
        try:
            value = float(sample) if not isinstance(sample, (list, tuple)) else float(sample[0])
        except (TypeError, ValueError):
            result["details"].append({"type": "variable_not_numeric", "variable": var, "ok": False})
            result["passed"] = False
            continue
        ok = True
        if "min" in spec and value < spec["min"]:
            ok = False
        if "max" in spec and value > spec["max"]:
            ok = False
        result["details"].append({"type": "variable_numeric", "variable": var, "value": value, "ok": ok})
        if not ok:
            result["passed"] = False

    # d) 期望图表
    expected_charts = evaluator.get("expectedCharts", {})
    if expected_charts:
        n_charts = len(sandbox_result.get("charts", []))
        min_count = expected_charts.get("minCount", 1)
        if n_charts < min_count:
            result["details"].append({
                "type": "charts_missing", "expectedMin": min_count, "actual": n_charts, "ok": False,
            })
            result["passed"] = False
        else:
            result["details"].append({"type": "charts", "count": n_charts, "ok": True})

    # e) customCheck: 简单 "shape[1] == 4" 之类的，由前端用变量数据自行判断
    #    这里不做深度执行（沙箱外执行用户代码不安全），由前端展示变量后再判断

    if not result["passed"]:
        result["feedback"] = "运行结果未通过自动评测"
    else:
        result["score"] = 1  # 占位；具体得分由调用方按 step.score 设置
        result["feedback"] = "运行结果通过"
    return result
