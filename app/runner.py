import json
import os
import subprocess
import sys
import tempfile
import time
from typing import Any, Dict, List


RUNNER_HARNESS = r'''
import json
import math
import sys
import time
import traceback
from io import StringIO
from contextlib import redirect_stdout

# Optional data libraries
try:
    import pandas as pd
    import numpy as np
except ImportError:
    pd = None
    np = None

# Common LeetCode-style data structures available in user namespace
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Node:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []

class NestedInteger:
    def __init__(self, val=None):
        if isinstance(val, list):
            self._int = None
            self._list = [v if isinstance(v, NestedInteger) else NestedInteger(v) for v in val]
        elif isinstance(val, int):
            self._int = val
            self._list = None
        else:
            self._int = None
            self._list = []

    def isInteger(self) -> bool:
        return self._int is not None

    def getInteger(self):
        return self._int

    def getList(self):
        return self._list if self._list is not None else []

def build_linked_list(arr):
    dummy = ListNode(0)
    cur = dummy
    for x in arr:
        cur.next = ListNode(x)
        cur = cur.next
    return dummy.next

def linked_list_to_list(node):
    out = []
    seen = set()
    while node:
        if id(node) in seen:
            out.append("<cycle>")
            break
        seen.add(id(node))
        out.append(node.val)
        node = node.next
    return out

def build_tree(arr):
    if not arr:
        return None
    from collections import deque
    root = TreeNode(arr[0])
    q = deque([root])
    i = 1
    while q and i < len(arr):
        node = q.popleft()
        if i < len(arr) and arr[i] is not None:
            node.left = TreeNode(arr[i])
            q.append(node.left)
        i += 1
        if i < len(arr) and arr[i] is not None:
            node.right = TreeNode(arr[i])
            q.append(node.right)
        i += 1
    return root

def tree_to_list(root):
    if not root:
        return []
    from collections import deque
    out = []
    q = deque([root])
    while q:
        node = q.popleft()
        if node is None:
            out.append(None)
        else:
            out.append(node.val)
            q.append(node.left)
            q.append(node.right)
    while out and out[-1] is None:
        out.pop()
    return out

def df_to_preview(val, max_rows=20):
    if pd is not None and isinstance(val, pd.DataFrame):
        truncated = len(val) > max_rows
        sub = val.head(max_rows)
        rows = []
        for _, row in sub.iterrows():
            r = []
            for item in row.tolist():
                if item is None or (isinstance(item, float) and math.isnan(item)):
                    r.append(None)
                elif pd.isna(item) is True:
                    r.append(None)
                elif hasattr(item, "isoformat"):
                    r.append(item.isoformat()[:19].replace("T", " "))
                elif isinstance(item, (np.integer,)):
                    r.append(int(item))
                elif isinstance(item, (np.floating,)):
                    r.append(round(float(item), 6))
                elif isinstance(item, (np.bool_,)):
                    r.append(bool(item))
                else:
                    r.append(item)
            rows.append(r)
        return {
            "type": "dataframe",
            "columns": [str(c) for c in val.columns.tolist()],
            "rows": rows,
            "shape": [int(val.shape[0]), int(val.shape[1])],
            "truncated": truncated,
        }
    if pd is not None and isinstance(val, pd.Series):
        return df_to_preview(val.to_frame(), max_rows=max_rows)
    return None

def safe_json(obj):
    if obj is None or isinstance(obj, (bool, int, str)):
        return obj
    if isinstance(obj, float):
        if math.isnan(obj) or math.isinf(obj):
            return str(obj)
        return round(obj, 6)
    if np is not None:
        if isinstance(obj, np.integer):
            return int(obj)
        if isinstance(obj, np.floating):
            return round(float(obj), 6)
        if isinstance(obj, np.bool_):
            return bool(obj)
        if isinstance(obj, np.ndarray):
            return safe_json(obj.tolist())
    if isinstance(obj, (list, tuple)):
        return [safe_json(x) for x in obj]
    if isinstance(obj, dict):
        return {str(k): safe_json(v) for k, v in obj.items()}
    return repr(obj)

def compare_dataframes(actual, expected, ignore_index=True, ignore_row_order=False, float_tol=1e-4):
    if pd is None:
        return False, "pandas is not installed"
    if not isinstance(actual, pd.DataFrame):
        return False, f"Expected a pandas.DataFrame, got {type(actual).__name__}"
    if list(actual.columns) != list(expected.columns):
        return False, f"Column mismatch: got {list(actual.columns)}, expected {list(expected.columns)}"
    if len(actual) != len(expected):
        return False, f"Row count mismatch: got {len(actual)} rows, expected {len(expected)} rows"

    a = actual.copy()
    e = expected.copy()
    if ignore_index:
        a = a.reset_index(drop=True)
        e = e.reset_index(drop=True)
    if ignore_row_order and len(a) > 0:
        cols = list(e.columns)
        a = a.sort_values(by=cols, kind="mergesort", na_position="last").reset_index(drop=True)
        e = e.sort_values(by=cols, kind="mergesort", na_position="last").reset_index(drop=True)

    for col in e.columns:
        sa = a[col]
        se = e[col]
        if pd.api.types.is_numeric_dtype(se) and pd.api.types.is_numeric_dtype(sa):
            va = sa.to_numpy(dtype=float, na_value=np.nan)
            ve = se.to_numpy(dtype=float, na_value=np.nan)
            both_nan = np.isnan(va) & np.isnan(ve)
            close = np.isclose(va, ve, atol=float_tol, rtol=1e-4)
            if not np.all(both_nan | close):
                return False, f"Values differ in numeric column '{col}'"
        else:
            for idx in range(len(e)):
                va = sa.iloc[idx]
                ve = se.iloc[idx]
                na_a = pd.isna(va)
                na_e = pd.isna(ve)
                if isinstance(na_a, (bool, np.bool_)) and isinstance(na_e, (bool, np.bool_)) and (na_a or na_e):
                    if na_a != na_e:
                        return False, f"Null mismatch in column '{col}' at row {idx}: got {va!r}, expected {ve!r}"
                    continue
                if hasattr(va, "isoformat") and hasattr(ve, "isoformat"):
                    if str(va)[:19] != str(ve)[:19]:
                        return False, f"Datetime mismatch in column '{col}' at row {idx}: got {va}, expected {ve}"
                    continue
                if va != ve:
                    return False, f"Value mismatch in column '{col}' at row {idx}: got {va!r}, expected {ve!r}"
    return True, "Exact match"

def normalize_unordered(val):
    if isinstance(val, list):
        if all(isinstance(x, list) for x in val):
            return sorted(sorted(x) if all(not isinstance(y, (list, dict)) for y in x) else x for x in val)
        return sorted(val)
    return val

def main():
    payload_path = sys.argv[1]
    with open(payload_path, "r", encoding="utf-8") as f:
        payload = json.load(f)

    user_code = payload["code"]
    mode = payload.get("mode", "tests")
    test_cases = payload.get("test_cases", [])

    ns = {
        "__name__": "__main__",
        "ListNode": ListNode,
        "TreeNode": TreeNode,
        "Node": Node,
        "NestedInteger": NestedInteger,
        "build_linked_list": build_linked_list,
        "linked_list_to_list": linked_list_to_list,
        "build_tree": build_tree,
        "tree_to_list": tree_to_list,
    }
    if pd is not None:
        ns["pd"] = pd
        ns["np"] = np

    # Common standard library helpers for convenience
    import collections, heapq, bisect, itertools, functools, math as _math, re
    ns.update({
        "collections": collections,
        "defaultdict": collections.defaultdict,
        "Counter": collections.Counter,
        "deque": collections.deque,
        "heapq": heapq,
        "bisect": bisect,
        "itertools": itertools,
        "functools": functools,
        "lru_cache": functools.lru_cache,
        "math": _math,
        "re": re,
    })

    from typing import List, Dict, Optional, Tuple, Set, Any
    ns.update({"List": List, "Dict": Dict, "Optional": Optional, "Tuple": Tuple, "Set": Set, "Any": Any})

    stdout_buf = StringIO()
    start_all = time.perf_counter()

    if mode == "sandbox":
        try:
            with redirect_stdout(stdout_buf):
                exec(compile(user_code, "<user_code>", "exec"), ns)
            elapsed = round((time.perf_counter() - start_all) * 1000, 2)
            preview = None
            for candidate in ("result", "df_out", "output", "df"):
                if candidate in ns and pd is not None and isinstance(ns[candidate], (pd.DataFrame, pd.Series)):
                    preview = df_to_preview(ns[candidate])
                    break
            print(json.dumps({
                "ok": True,
                "stdout": stdout_buf.getvalue(),
                "elapsed_ms": elapsed,
                "results": [],
                "passed": 0,
                "total": 0,
                "sandbox_preview": preview,
            }))
        except Exception:
            print(json.dumps({
                "ok": False,
                "error": traceback.format_exc(),
                "stdout": stdout_buf.getvalue(),
                "elapsed_ms": round((time.perf_counter() - start_all) * 1000, 2),
                "results": [],
                "passed": 0,
                "total": 0,
            }))
        return

    try:
        with redirect_stdout(stdout_buf):
            exec(compile(user_code, "<solution>", "exec"), ns)
    except Exception:
        print(json.dumps({
            "ok": False,
            "error": traceback.format_exc(),
            "stdout": stdout_buf.getvalue(),
            "elapsed_ms": round((time.perf_counter() - start_all) * 1000, 2),
            "results": [],
            "passed": 0,
            "total": len(test_cases),
        }))
        return

    results = []
    passed_count = 0

    for idx, tc in enumerate(test_cases):
        kind = tc.get("kind", "function")
        t0 = time.perf_counter()
        case_buf = StringIO()
        try:
            with redirect_stdout(case_buf):
                if kind == "dataframe":
                    env = dict(ns)
                    exec(compile(tc["setup_code"], f"<case_{idx}_setup>", "exec"), env)
                    input_names = tc.get("input_names", [])
                    input_previews = {}
                    args = []
                    for name in input_names:
                        obj = env[name]
                        p = df_to_preview(obj)
                        if p:
                            input_previews[name] = p
                        args.append(obj.copy() if hasattr(obj, "copy") else obj)

                    fn_name = tc["fn_name"]
                    if fn_name not in env:
                        raise NameError(f"Function '{fn_name}' is not defined.")
                    extra_args = tc.get("extra_args", [])
                    actual = env[fn_name](*args, *extra_args)

                    expected_env = dict(env)
                    exec(compile(tc["expected_code"], f"<case_{idx}_expected>", "exec"), expected_env)
                    expected = expected_env["expected"]

                    if isinstance(expected, pd.DataFrame):
                        ok, reason = compare_dataframes(
                            actual,
                            expected,
                            ignore_index=tc.get("ignore_index", True),
                            ignore_row_order=tc.get("ignore_row_order", False),
                        )
                        actual_preview = df_to_preview(actual)
                        expected_preview = df_to_preview(expected)
                        res_entry = {
                            "index": idx + 1,
                            "name": tc.get("name", f"Case {idx + 1}"),
                            "passed": ok,
                            "reason": reason,
                            "inputs": input_previews,
                            "expected_preview": expected_preview,
                            "actual_preview": actual_preview,
                            "expected_text": None if expected_preview else repr(expected),
                            "actual_text": None if actual_preview else repr(actual),
                            "elapsed_ms": round((time.perf_counter() - t0) * 1000, 2),
                            "stdout": case_buf.getvalue(),
                        }
                    else:
                        ok = actual == expected
                        res_entry = {
                            "index": idx + 1,
                            "name": tc.get("name", f"Case {idx + 1}"),
                            "passed": bool(ok),
                            "reason": "Exact match" if ok else f"Expected {expected!r}, got {actual!r}",
                            "inputs": input_previews,
                            "expected_text": repr(safe_json(expected)),
                            "actual_text": repr(safe_json(actual)),
                            "elapsed_ms": round((time.perf_counter() - t0) * 1000, 2),
                            "stdout": case_buf.getvalue(),
                        }
                    if res_entry["passed"]:
                        passed_count += 1
                    results.append(res_entry)

                elif kind == "class_ops":
                    cls_name = tc["class_name"]
                    if cls_name not in ns:
                        raise NameError(f"Class '{cls_name}' is not defined.")
                    ops = tc["ops"]
                    op_args = tc["args"]
                    expected = tc["expected"]
                    instance = ns[cls_name](*op_args[0])
                    actual = [None]
                    for op, arg in zip(ops[1:], op_args[1:]):
                        actual.append(getattr(instance, op)(*arg))
                    ok = (actual == expected)
                    if ok:
                        passed_count += 1
                    results.append({
                        "index": idx + 1,
                        "name": tc.get("name", f"Case {idx + 1}"),
                        "passed": ok,
                        "reason": "All operations matched" if ok else f"Expected {expected}, got {actual}",
                        "input_text": f"ops={ops}, args={op_args}",
                        "expected_text": json.dumps(expected),
                        "actual_text": json.dumps(actual),
                        "elapsed_ms": round((time.perf_counter() - t0) * 1000, 2),
                        "stdout": case_buf.getvalue(),
                    })

                elif kind == "custom":
                    env = dict(ns)
                    exec(compile(tc["test_code"], f"<case_{idx}_custom>", "exec"), env)
                    ok = bool(env.get("passed", False))
                    if ok:
                        passed_count += 1
                    results.append({
                        "index": idx + 1,
                        "name": tc.get("name", f"Case {idx + 1}"),
                        "passed": ok,
                        "reason": env.get("reason", "Passed" if ok else "Failed"),
                        "input_text": tc.get("input_text", ""),
                        "expected_text": str(env.get("expected_str", tc.get("expected_text", ""))),
                        "actual_text": str(env.get("actual_str", "")),
                        "elapsed_ms": round((time.perf_counter() - t0) * 1000, 2),
                        "stdout": case_buf.getvalue(),
                    })

                else:
                    fn_name = tc["fn_name"]
                    if fn_name not in ns:
                        raise NameError(f"Function '{fn_name}' is not defined.")
                    args = list(tc.get("args", []))
                    if kind == "linked_list":
                        args = [build_linked_list(a) if isinstance(a, list) else a for a in args]
                    elif kind == "tree":
                        args = [build_tree(a) if isinstance(a, list) else a for a in args]

                    actual = ns[fn_name](*args)

                    if kind == "linked_list":
                        actual_cmp = linked_list_to_list(actual)
                    elif kind == "tree" and isinstance(actual, TreeNode):
                        actual_cmp = tree_to_list(actual)
                    elif kind == "tree" and actual is None and tc.get("expected_is_tree", False):
                        actual_cmp = []
                    else:
                        actual_cmp = actual

                    expected = tc["expected"]
                    if kind == "unordered_list":
                        ok = normalize_unordered(actual_cmp) == normalize_unordered(expected)
                    elif kind == "unordered_outer_list":
                        ok = isinstance(actual_cmp, list) and sorted(actual_cmp) == sorted(expected)
                    elif kind == "approx_float":
                        tol = tc.get("tol", 1e-3)
                        if isinstance(expected, (list, tuple)) and isinstance(actual_cmp, (list, tuple)):
                            ok = len(actual_cmp) == len(expected) and all(abs(a - b) <= tol for a, b in zip(actual_cmp, expected))
                        else:
                            ok = abs(float(actual_cmp) - float(expected)) <= tol
                    elif kind == "in_place_list":
                        # Function mutates args[0] in place or returns value
                        target = args[0]
                        ok = (target == expected) if actual_cmp is None else (actual_cmp == expected)
                        actual_cmp = target if actual is None else actual_cmp
                    else:
                        ok = (actual_cmp == expected)

                    if ok:
                        passed_count += 1
                    results.append({
                        "index": idx + 1,
                        "name": tc.get("name", f"Case {idx + 1}"),
                        "passed": bool(ok),
                        "reason": "Passed" if ok else f"Expected {expected!r}, got {actual_cmp!r}",
                        "input_text": tc.get("input_text", repr(tc.get("args", []))),
                        "expected_text": json.dumps(safe_json(expected)),
                        "actual_text": json.dumps(safe_json(actual_cmp)),
                        "elapsed_ms": round((time.perf_counter() - t0) * 1000, 2),
                        "stdout": case_buf.getvalue(),
                    })

        except Exception as exc:
            results.append({
                "index": idx + 1,
                "name": tc.get("name", f"Case {idx + 1}"),
                "passed": False,
                "reason": f"{type(exc).__name__}: {exc}",
                "traceback": traceback.format_exc(),
                "input_text": tc.get("input_text", ""),
                "expected_text": tc.get("expected_text", ""),
                "actual_text": "Runtime Error",
                "elapsed_ms": round((time.perf_counter() - t0) * 1000, 2),
                "stdout": case_buf.getvalue(),
            })

    print(json.dumps({
        "ok": True,
        "stdout": stdout_buf.getvalue(),
        "elapsed_ms": round((time.perf_counter() - start_all) * 1000, 2),
        "results": results,
        "passed": passed_count,
        "total": len(test_cases),
    }))

if __name__ == "__main__":
    main()
'''


def execute_python_code(
    code: str,
    test_cases: List[Dict[str, Any]] | None = None,
    mode: str = "tests",
    timeout_sec: int = 8,
) -> Dict[str, Any]:
    """Run user Python code in an isolated subprocess with a strict timeout."""
    with tempfile.TemporaryDirectory() as tmpdir:
        harness_path = os.path.join(tmpdir, "harness.py")
        payload_path = os.path.join(tmpdir, "payload.json")
        with open(harness_path, "w", encoding="utf-8") as f:
            f.write(RUNNER_HARNESS)
        with open(payload_path, "w", encoding="utf-8") as f:
            json.dump({"code": code, "test_cases": test_cases or [], "mode": mode}, f)

        t0 = time.perf_counter()
        try:
            proc = subprocess.run(
                [sys.executable, harness_path, payload_path],
                capture_output=True,
                text=True,
                timeout=timeout_sec,
                cwd=tmpdir,
            )
        except subprocess.TimeoutExpired:
            return {
                "ok": False,
                "error": f"Time Limit Exceeded ({timeout_sec}s). Check for infinite loops or non-optimal complexity.",
                "stdout": "",
                "elapsed_ms": timeout_sec * 1000,
                "results": [],
                "passed": 0,
                "total": len(test_cases or []),
            }

        if proc.returncode != 0:
            err = proc.stderr.strip() or proc.stdout.strip() or f"Process exited with code {proc.returncode}"
            return {
                "ok": False,
                "error": err,
                "stdout": proc.stdout,
                "elapsed_ms": round((time.perf_counter() - t0) * 1000, 2),
                "results": [],
                "passed": 0,
                "total": len(test_cases or []),
            }

        try:
            return json.loads(proc.stdout)
        except json.JSONDecodeError:
            return {
                "ok": False,
                "error": f"Invalid runner output:\n{proc.stdout}\n{proc.stderr}",
                "stdout": proc.stdout,
                "elapsed_ms": round((time.perf_counter() - t0) * 1000, 2),
                "results": [],
                "passed": 0,
                "total": len(test_cases or []),
            }
