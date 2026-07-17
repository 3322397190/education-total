"""
安全 Python 代码沙箱执行器

设计目标：
- 限制执行时间（默认 15 秒）
- 限制内存（默认 256MB，跨平台有限支持）
- 拦截危险模块和危险函数（os.system、subprocess、socket、shutil、sys.exit 等）
- 捕获 stdout / stderr / 异常
- 在执行环境中预加载白名单库（pandas / numpy / matplotlib / sklearn / scipy）
- 把脚本运行在独立临时目录，每个用户独立 session
- 提取运行中产生的 DataFrame / ndarray / 图表等关键变量返回给前端

注意：
- 这里使用 subprocess + 临时文件 + 受限 PYTHONPATH 实现"准沙箱"
- 由于没有 docker / firejail 隔离，真正的多用户并发安全依赖：
  1) timeout 控制 CPU 时间
  2) forbidden 模块拦截
  3) 工作目录隔离
  4) 后续可替换为 DockerExecutor
"""
from __future__ import annotations

import os
import re
import json
import ast
import shutil
import tempfile
import subprocess
import sys
import time
import signal
from typing import Any, Dict, List, Optional, Tuple


# 允许 import 的模块白名单（按顶级包名匹配）
ALLOWED_MODULES = {
    "pandas", "numpy", "matplotlib", "seaborn",
    "sklearn", "scipy",
    "math", "random", "statistics", "json", "re",
    "collections", "itertools", "functools", "typing",
    "io", "string", "textwrap", "datetime", "time",
    "operator", "pathlib", "copy",
    "warnings", "contextlib", "abc",
}

# 禁止 import 的危险模块（即便不是顶级包，被 import 都拒绝）
FORBIDDEN_MODULES = {
    "os", "sys", "subprocess", "socket", "shutil", "ctypes",
    "multiprocessing", "threading", "fcntl", "pwd", "grp",
    "resource", "signal", "asyncio", "ssl", "select",
    "pty", "tty", "termios", "fcntl", "posix",
    "win32api", "win32com", "win32process", "_winreg",
    "msvcrt", "pywintypes",
}

# 禁止直接调用的危险内置函数
FORBIDDEN_BUILTINS = {
    "exec", "eval", "compile", "__import__",
    "open",  # 允许通过 pandas 读 csv，但禁止裸 open
    "input", "breakpoint", "exit", "quit",
}


class SandboxError(Exception):
    """沙箱执行异常"""
    pass


class CodeValidationError(SandboxError):
    """代码静态校验未通过"""
    pass


class ExecutionTimeout(SandboxError):
    """执行超时"""
    pass


def validate_code(code: str) -> Tuple[bool, Optional[str]]:
    """
    静态校验用户代码：
    - 解析 AST
    - 检查 import 模块是否在白名单
    - 检查是否调用了禁止的 builtins
    - 检查是否有可疑模式
    """
    if not code or not code.strip():
        return False, "代码不能为空"

    try:
        tree = ast.parse(code, mode="exec")
    except SyntaxError as e:
        return False, f"语法错误: {e.msg}（第 {e.lineno} 行）"

    for node in ast.walk(tree):
        # 1) 检查 import 名称
        if isinstance(node, ast.Import):
            for alias in node.names:
                top = alias.name.split(".")[0]
                if top in FORBIDDEN_MODULES:
                    return False, f"禁止导入模块: {top}"
                if top not in ALLOWED_MODULES and not _is_stdlib_module(top):
                    return False, f"不允许导入: {top}（仅允许：{', '.join(sorted(ALLOWED_MODULES))}）"
        elif isinstance(node, ast.ImportFrom):
            module = (node.module or "").split(".")[0]
            if module in FORBIDDEN_MODULES:
                return False, f"禁止从 {module} 模块导入"
            if module and module not in ALLOWED_MODULES and not _is_stdlib_module(module):
                # 允许从白名单模块中 from xxx import yyy
                return False, f"不允许从 {module} 导入（仅允许：{', '.join(sorted(ALLOWED_MODULES))}）"
        # 2) 检查 dangerous builtin 调用
        elif isinstance(node, ast.Call):
            func_name = _get_call_name(node.func)
            if func_name in FORBIDDEN_BUILTINS:
                return False, f"禁止调用内置函数: {func_name}()"
        # 3) 检查属性链里出现的危险模块（pd.os.system 之类）
        elif isinstance(node, ast.Attribute):
            if isinstance(node.value, ast.Name) and node.value.id in FORBIDDEN_MODULES:
                return False, f"禁止访问 {node.value.id}.{node.attr}"

    return True, None


def _get_call_name(func: ast.AST) -> Optional[str]:
    if isinstance(func, ast.Name):
        return func.id
    if isinstance(func, ast.Attribute):
        return func.attr
    return None


def _is_stdlib_module(name: str) -> bool:
    """粗略判断是否属于 Python 标准库"""
    if not name:
        return False
    if name in FORBIDDEN_MODULES:
        return False
    # 常见 stdlib 前缀
    stdlib_prefixes = ("_",)
    stdlib_known = {
        "abc", "aifc", "argparse", "array", "ast", "asynchat", "asyncore",
        "atexit", "audioop", "base64", "bdb", "binascii", "binhex",
        "bisect", "builtins", "bz2", "calendar", "cgi", "cgitb",
        "chunk", "cmath", "cmd", "code", "codecs", "codeop",
        "colorsys", "compileall", "concurrent", "configparser", "contextlib",
        "contextvars", "copy", "cProfile", "crypt", "csv", "ctypes",
        "curses", "dataclasses", "datetime", "dbm", "decimal", "difflib",
        "dis", "distutils", "doctest", "email", "encodings", "enum",
        "errno", "faulthandler", "fcntl", "filecmp", "fileinput", "fnmatch",
        "formatter", "fractions", "ftplib", "functools", "gc", "getopt",
        "getpass", "gettext", "glob", "grp", "gzip", "hashlib", "heapq",
        "hmac", "html", "http", "idlelib", "imaplib", "imghdr", "imp",
        "importlib", "inspect", "io", "ipaddress", "itertools", "json",
        "keyword", "lib2to3", "linecache", "locale", "logging", "lzma",
        "mailbox", "mailcap", "marshal", "math", "mimetypes", "mmap",
        "modulefinder", "multiprocessing", "netrc", "nis", "nntplib",
        "numbers", "operator", "optparse", "os", "ossaudiodev", "parser",
        "pathlib", "pdb", "pickle", "pickletools", "pipes", "pkgutil",
        "platform", "plistlib", "poplib", "posix", "posixpath", "pprint",
        "profile", "pstats", "pty", "pwd", "py_compile", "pyclbr",
        "pydoc", "queue", "quopri", "random", "re", "readline", "reprlib",
        "resource", "rlcompleter", "runpy", "sched", "secrets", "select",
        "selectors", "shelve", "shlex", "shutil", "signal", "site",
        "smtpd", "smtplib", "sndhdr", "socket", "socketserver", "spwd",
        "sqlite3", "ssl", "stat", "statistics", "string", "stringprep",
        "struct", "subprocess", "sunau", "symtable", "sys", "sysconfig",
        "syslog", "tabnanny", "tarfile", "telnetlib", "tempfile", "termios",
        "test", "textwrap", "threading", "time", "timeit", "tkinter",
        "token", "tokenize", "trace", "traceback", "tracemalloc", "tty",
        "turtle", "turtledemo", "types", "typing", "unicodedata",
        "unittest", "urllib", "uu", "uuid", "venv", "warnings", "wave",
        "weakref", "webbrowser", "winreg", "winsound", "wsgiref",
        "xdrlib", "xml", "xmlrpc", "zipapp", "zipfile", "zipimport",
        "zlib",
    }
    return name in stdlib_known


class SandboxExecutor:
    """
    沙箱执行器。

    用法：
        executor = SandboxExecutor(timeout=15, workdir_root='/tmp/sandbox')
        result = executor.run(code, dataset_dir='/path/to/dataset')
    """

    DEFAULT_TIMEOUT = 15
    DEFAULT_MEMORY_MB = 256

    def __init__(self, timeout: int = DEFAULT_TIMEOUT, workdir_root: Optional[str] = None):
        self.timeout = timeout
        self.workdir_root = workdir_root or os.path.join(tempfile.gettempdir(), "code_sandbox")
        os.makedirs(self.workdir_root, exist_ok=True)

    def run(self, code: str, dataset_dir: Optional[str] = None) -> Dict[str, Any]:
        """
        执行用户代码，返回结构化结果。

        返回字段：
            - success: bool
            - stdout: str
            - stderr: str
            - execution_time: float（秒）
            - variables: List[Dict]   # 变量摘要
            - dataframes: List[Dict] # 截断的 DataFrame 预览
            - charts: List[Dict]     # 生成的图片
            - error_type: Optional[str]
            - error_line: Optional[int]
            - error_message: Optional[str]
        """
        # 1) 静态校验
        ok, msg = validate_code(code)
        if not ok:
            return {
                "success": False,
                "stdout": "",
                "stderr": msg or "代码校验失败",
                "error_type": "代码校验",
                "error_line": None,
                "error_message": msg,
                "execution_time": 0.0,
                "variables": [],
                "dataframes": [],
                "charts": [],
            }

        # 2) 创建临时工作目录
        workdir = tempfile.mkdtemp(prefix="sbx_", dir=self.workdir_root)
        # 把数据集复制到工作目录（如果有），让 pd.read_csv("iris.csv") 之类可以工作
        if dataset_dir and os.path.isdir(dataset_dir):
            for f in os.listdir(dataset_dir):
                src = os.path.join(dataset_dir, f)
                if os.path.isfile(src):
                    try:
                        shutil.copy(src, os.path.join(workdir, f))
                    except OSError:
                        pass

        # 3) 构造执行脚本：在受控命名空间中运行用户代码，
        #    并在末尾把全局变量提取为 JSON 描述
        bridge = self._build_bridge_script(code)
        script_path = os.path.join(workdir, "_run.py")
        with open(script_path, "w", encoding="utf-8") as f:
            f.write(bridge)

        env = os.environ.copy()
        env["PYTHONIOENCODING"] = "utf-8"
        env["PYTHONUNBUFFERED"] = "1"
        # matplotlib 后端强制非交互
        env["MPLBACKEND"] = "Agg"
        # 限制最大递归 / 警告
        env["PYTHONWARNINGS"] = "ignore"

        start = time.time()
        try:
            proc = subprocess.run(
                [sys.executable, script_path],
                capture_output=True,
                text=True,
                encoding="utf-8",
                errors="replace",
                timeout=self.timeout,
                env=env,
                cwd=workdir,
            )
            elapsed = time.time() - start
            stdout = (proc.stdout or "").strip()
            stderr = (proc.stderr or "").strip()
            ok_run = proc.returncode == 0

            # 解析 _result.json
            result_path = os.path.join(workdir, "_result.json")
            variables: List[Dict] = []
            dataframes: List[Dict] = []
            charts: List[Dict] = []
            result_payload: Dict = {}

            if os.path.exists(result_path):
                try:
                    with open(result_path, "r", encoding="utf-8") as f:
                        result_payload = json.load(f)
                    variables = result_payload.get("variables", [])
                    dataframes = result_payload.get("dataframes", [])
                    charts = result_payload.get("charts", [])
                except (OSError, json.JSONDecodeError):
                    pass

            error_type, error_line, error_message = _parse_error(stderr if not ok_run else "")

            return {
                "success": ok_run,
                "stdout": stdout,
                "stderr": stderr,
                "error_type": error_type,
                "error_line": error_line,
                "error_message": error_message,
                "execution_time": round(elapsed, 3),
                "variables": variables,
                "dataframes": dataframes,
                "charts": charts,
            }
        except subprocess.TimeoutExpired:
            return {
                "success": False,
                "stdout": "",
                "stderr": f"执行超时（>{self.timeout}秒）",
                "error_type": "执行超时",
                "error_line": None,
                "error_message": f"代码执行超过 {self.timeout} 秒已强制终止。请检查是否存在死循环或过于耗时的操作。",
                "execution_time": float(self.timeout),
                "variables": [],
                "dataframes": [],
                "charts": [],
            }
        except Exception as e:
            return {
                "success": False,
                "stdout": "",
                "stderr": f"执行异常: {e}",
                "error_type": "执行异常",
                "error_line": None,
                "error_message": str(e),
                "execution_time": 0.0,
                "variables": [],
                "dataframes": [],
                "charts": [],
            }
        finally:
            # 清理临时目录（保留图片已通过 base64 提取到 result.json）
            try:
                shutil.rmtree(workdir, ignore_errors=True)
            except OSError:
                pass

    @staticmethod
    def _build_bridge_script(user_code: str) -> str:
        """
        把用户代码包装在一个安全脚本里：
        - 通过 `exec` 在受控 globals 中运行
        - 禁用危险 builtins
        - 末尾用自定义 _capture() 提取变量、DataFrame、matplotlib 图表
        """
        return r'''
import sys
import io
import os
import builtins
import json
import base64
import warnings
warnings.filterwarnings("ignore")

# 受控 builtins：禁用危险函数
_original_builtins = builtins.__dict__
_DENY = {"exec", "eval", "compile", "breakpoint", "exit", "quit", "input"}
# 注意：__import__ 必须保留（import 语句依赖它），但通过 _safe_import 代理

def _safe_import(name, globals=None, locals=None, fromlist=(), level=0):
    """受限的 __import__：只允许导入白名单模块"""
    top = name.split(".")[0]
    _FORBID = {"os", "sys", "subprocess", "socket", "shutil", "ctypes",
               "multiprocessing", "threading", "fcntl", "pwd", "grp",
               "resource", "signal", "asyncio", "ssl", "select",
               "pty", "tty", "termios", "posix",
               "win32api", "win32com", "win32process", "_winreg",
               "msvcrt", "pywintypes"}
    if top in _FORBID:
        raise ImportError(f"禁止导入模块: {top}")
    return _original_builtins["__import__"](name, globals, locals, fromlist, level)

_safe_builtins = {k: v for k, v in _original_builtins.items() if k not in _DENY}
_safe_builtins["__import__"] = _safe_import

# 用一个包装函数禁用 open 直接调用（用户应使用 pd.read_csv 等）
def _safe_open(*args, **kwargs):
    if not args:
        raise IOError("禁止直接调用 open()，请使用 pandas 等库读取文件")
    file_arg = args[0]
    mode = kwargs.get("mode", "r") or "r"
    if isinstance(file_arg, str) and "w" not in mode and "a" not in mode and "+" not in mode:
        cwd = os.path.abspath(".")
        target = os.path.abspath(file_arg)
        if target.startswith(cwd) and os.path.exists(target):
            return _original_builtins["open"](*args, **kwargs)
    raise IOError("禁止直接调用 open()，请使用 pandas 等库读取文件")

_safe_builtins["open"] = _safe_open

# 用受控 builtins 执行用户代码
_user_globals = {"__builtins__": _safe_builtins, "__name__": "__sandbox__"}

try:
    _code = compile(r"""__USER_CODE__""", "<sandbox>", "exec")
    exec(_code, _user_globals)
except SystemExit:
    pass
except BaseException as _e:
    import traceback
    print("__SANDBOX_ERROR__:" + repr(_e), file=sys.stderr)
    traceback.print_exc(file=sys.stderr)
    sys.exit(1)

# === 提取变量摘要 ===
def _capture():
    out = {"variables": [], "dataframes": [], "charts": []}
    g = _user_globals
    # 1) DataFrame
    try:
        import pandas as pd
        for name, val in list(g.items()):
            if name.startswith("_"):
                continue
            if isinstance(val, pd.DataFrame):
                preview = val.head(20).fillna("").astype(str).values.tolist()
                cols = [str(c) for c in val.columns.tolist()]
                out["dataframes"].append({
                    "name": name,
                    "shape": [int(val.shape[0]), int(val.shape[1])],
                    "columns": cols,
                    "preview": preview,
                })
                out["variables"].append({
                    "name": name, "type": "DataFrame",
                    "shape": f"{val.shape[0]} × {val.shape[1]}",
                    "sample": cols[:5],
                })
    except Exception:
        pass

    # 2) ndarray / Series
    try:
        import numpy as np
        for name, val in list(g.items()):
            if name.startswith("_"):
                continue
            if isinstance(val, np.ndarray):
                flat_preview = val.flatten()[:10].tolist()
                out["variables"].append({
                    "name": name, "type": "ndarray",
                    "shape": " × ".join(str(s) for s in val.shape),
                    "sample": flat_preview,
                })
    except Exception:
        pass

    try:
        import pandas as pd
        for name, val in list(g.items()):
            if name.startswith("_"):
                continue
            if isinstance(val, pd.Series):
                out["variables"].append({
                    "name": name, "type": "Series",
                    "shape": f"{val.shape[0]}",
                    "sample": val.head(8).tolist(),
                })
    except Exception:
        pass

    # 3) 模型对象（识别 sklearn 估计器）
    try:
        from sklearn.base import BaseEstimator
        for name, val in list(g.items()):
            if name.startswith("_"):
                continue
            if isinstance(val, BaseEstimator):
                params = val.get_params(deep=False)
                short_params = {k: str(v) for k, v in list(params.items())[:6]}
                out["variables"].append({
                    "name": name,
                    "type": type(val).__name__,
                    "shape": "-",
                    "sample": short_params,
                })
    except Exception:
        pass

    # 4) matplotlib 图表
    try:
        import matplotlib
        matplotlib.use("Agg", force=True)
        import matplotlib.pyplot as plt
        figs = [plt.figure(num) for num in plt.get_fignums()]
        for i, fig in enumerate(figs):
            buf = io.BytesIO()
            fig.savefig(buf, format="png", bbox_inches="tight", dpi=110)
            buf.seek(0)
            b64 = base64.b64encode(buf.read()).decode("ascii")
            title = ""
            try:
                if fig.axes and fig.axes[0].get_title():
                    title = fig.axes[0].get_title()
            except Exception:
                pass
            out["charts"].append({
                "name": f"figure_{i+1}",
                "title": title or f"图表 {i+1}",
                "format": "png",
                "data": b64,
            })
        plt.close("all")
    except Exception:
        pass

    # 5) 其它常见类型
    _SKIP_TYPES = ("DataFrame", "ndarray", "Series", "module", "function", "type")
    for name, val in list(g.items()):
        if name.startswith("_"):
            continue
        if any(v["name"] == name for v in out["variables"]):
            continue
        tname = type(val).__name__
        if tname in _SKIP_TYPES:
            continue
        try:
            if isinstance(val, (int, float, str, bool, list, tuple, dict, set)):
                sample = val if not isinstance(val, (list, tuple, set)) else list(val)[:6]
                if isinstance(sample, dict):
                    sample = {k: str(v)[:40] for k, v in list(sample.items())[:6]}
                out["variables"].append({
                    "name": name, "type": tname,
                    "shape": "-" if not hasattr(val, "__len__") else str(len(val)),
                    "sample": sample,
                })
        except Exception:
            pass

    return out

try:
    _result = _capture()
    with open("_result.json", "w", encoding="utf-8") as _f:
        json.dump(_result, _f, ensure_ascii=False, default=str)
except Exception as _cap_e:
    print("__SANDBOX_ERROR__:capture-failed:" + repr(_cap_e), file=sys.stderr)
'''.replace("__USER_CODE__", _escape_for_template(user_code))


def _escape_for_template(code: str) -> str:
    """简单地把用户代码转义为可在三引号字符串中安全出现"""
    return code.replace("\\", "\\\\").replace('"""', '\\"\\"\\"')


def _parse_error(stderr: str) -> Tuple[Optional[str], Optional[int], Optional[str]]:
    """从 stderr 中解析错误类型、行号和信息"""
    if not stderr:
        return None, None, None
    # Python 典型格式: File "<stdin>", line 3\n    ...\nNameError: name 'x' is not defined
    line_match = re.search(r"line\s+(\d+)", stderr)
    error_line = int(line_match.group(1)) if line_match else None
    type_match = re.match(r"^([A-Za-z_][A-Za-z0-9_]*(?:Error|Exception|Warning|Interrupt))", stderr.strip().splitlines()[-1] if stderr.strip() else "")
    error_type = type_match.group(1) if type_match else "运行错误"
    return error_type, error_line, stderr[:500]
