import math
import os
from typing import Any, Dict, List, Optional
import pandas as pd
import numpy as np
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel

from app.problems_sprint import DAYS_META, SPRINT_PROBLEMS
from app.problems_studyplan import STUDYPLAN_META, WEEKS_META, STUDYPLAN_PROBLEMS
from app.problems_dataframe import DF_CATEGORIES, DATAFRAME_PROBLEMS, DATAFRAME_COOKBOOK
from app.runner import execute_python_code
from app.storage import (
    load_progress,
    mark_attempt,
    save_draft,
    toggle_bookmark,
    save_note,
    save_progress,
    set_solved_status,
    batch_mark_solved,
    import_progress_data,
    _default_state,
)


app = FastAPI(title="PySprint — 15-Week LeetCode Study Plan & DataFrame Lab")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

BASE_DIR = os.path.dirname(os.path.dirname(__file__))
STATIC_DIR = os.path.join(BASE_DIR, "static")


def _df_preview(df: Any, max_rows: int = 12) -> Optional[Dict[str, Any]]:
    if not isinstance(df, pd.DataFrame):
        return None
    sub = df.head(max_rows)
    rows = []
    for _, row in sub.iterrows():
        r = []
        for item in row.tolist():
            if item is None:
                r.append(None)
            elif isinstance(item, (float, np.floating)):
                fval = float(item)
                if math.isnan(fval):
                    r.append(None)
                elif math.isinf(fval):
                    r.append(str(fval))
                else:
                    r.append(round(fval, 4))
            elif pd.isna(item) is True:
                r.append(None)
            elif hasattr(item, "isoformat"):
                r.append(item.isoformat()[:19].replace("T", " "))
            elif isinstance(item, np.integer):
                r.append(int(item))
            elif isinstance(item, np.bool_):
                r.append(bool(item))
            else:
                r.append(item)
        rows.append(r)
    return {
        "columns": [str(c) for c in df.columns.tolist()],
        "rows": rows,
        "shape": [int(df.shape[0]), int(df.shape[1])],
    }


def _build_df_sample_tables(problem: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    tcs = problem.get("test_cases", [])
    if not tcs or tcs[0].get("kind") != "dataframe":
        return None
    tc = tcs[0]
    env: Dict[str, Any] = {"pd": pd, "np": np}
    try:
        exec(compile(tc["setup_code"], "<preview_setup>", "exec"), env)
        inputs = {}
        for name in tc.get("input_names", []):
            p = _df_preview(env.get(name))
            if p:
                inputs[name] = p
        exec(compile(tc["expected_code"], "<preview_expected>", "exec"), env)
        expected = _df_preview(env.get("expected"))
        return {"inputs": inputs, "expected": expected}
    except Exception:
        return None


# Index all problems and precompute DataFrame table previews
ALL_PROBLEMS: List[Dict[str, Any]] = []
PROBLEMS_BY_ID: Dict[str, Dict[str, Any]] = {}

for p in STUDYPLAN_PROBLEMS + SPRINT_PROBLEMS + DATAFRAME_PROBLEMS:
    item = dict(p)
    if item["track"] == "dataframe":
        item["sample_tables"] = _build_df_sample_tables(item)
    ALL_PROBLEMS.append(item)
    PROBLEMS_BY_ID[item["id"]] = item


class RunRequest(BaseModel):
    problem_id: str
    code: str
    save_progress_flag: bool = True


class SandboxRequest(BaseModel):
    code: str


class DraftRequest(BaseModel):
    problem_id: str
    code: str


class BookmarkRequest(BaseModel):
    problem_id: str


class NoteRequest(BaseModel):
    problem_id: str
    note: str


@app.get("/")
def serve_index():
    return FileResponse(os.path.join(STATIC_DIR, "index.html"))


@app.get("/api/health")
def health_check():
    return {"status": "ok", "problems": len(ALL_PROBLEMS)}


@app.get("/api/curriculum")
def get_curriculum():
    # Strip raw test_code/setup_code internals only if desired; keeping problem metadata light & fast
    safe_problems = []
    for p in ALL_PROBLEMS:
        cp = {k: v for k, v in p.items() if k != "test_cases"}
        cp["test_count"] = len(p.get("test_cases", []))
        safe_problems.append(cp)

    return {
        "studyplan_meta": STUDYPLAN_META,
        "weeks": WEEKS_META,
        "days": DAYS_META,
        "df_categories": DF_CATEGORIES,
        "problems": safe_problems,
        "cookbook": DATAFRAME_COOKBOOK,
        "progress": load_progress(),
    }


@app.post("/api/run")
def run_problem(req: RunRequest):
    problem = PROBLEMS_BY_ID.get(req.problem_id)
    if not problem:
        raise HTTPException(status_code=404, detail="Problem not found")

    res = execute_python_code(
        code=req.code,
        test_cases=problem.get("test_cases", []),
        mode="tests",
        timeout_sec=8,
    )
    all_passed = bool(res.get("ok")) and res.get("total", 0) > 0 and res.get("passed") == res.get("total")
    if req.save_progress_flag:
        progress = mark_attempt(
            problem_id=req.problem_id,
            passed=all_passed,
            elapsed_ms=res.get("elapsed_ms", 0.0),
            code=req.code,
        )
    else:
        progress = load_progress()
    res["all_passed"] = all_passed
    res["progress"] = progress
    return res


@app.post("/api/sandbox")
def run_sandbox(req: SandboxRequest):
    return execute_python_code(code=req.code, mode="sandbox", timeout_sec=8)


@app.post("/api/draft")
def update_draft(req: DraftRequest):
    if req.problem_id not in PROBLEMS_BY_ID:
        raise HTTPException(status_code=404, detail="Problem not found")
    return {"progress": save_draft(req.problem_id, req.code)}


@app.post("/api/bookmark")
def update_bookmark(req: BookmarkRequest):
    if req.problem_id not in PROBLEMS_BY_ID:
        raise HTTPException(status_code=404, detail="Problem not found")
    return {"progress": toggle_bookmark(req.problem_id)}


@app.post("/api/note")
def update_note(req: NoteRequest):
    if req.problem_id not in PROBLEMS_BY_ID:
        raise HTTPException(status_code=404, detail="Problem not found")
    return {"progress": save_note(req.problem_id, req.note)}


class SolvedRequest(BaseModel):
    problem_id: str
    solved: bool


class BatchSolvedRequest(BaseModel):
    problem_ids: List[str]
    solved: bool = True


class ImportProgressRequest(BaseModel):
    data: Dict[str, Any]
    merge: bool = True


@app.post("/api/solved")
def update_solved(req: SolvedRequest):
    if req.problem_id not in PROBLEMS_BY_ID:
        raise HTTPException(status_code=404, detail="Problem not found")
    return {"progress": set_solved_status(req.problem_id, req.solved)}


@app.post("/api/solved/batch")
def update_solved_batch(req: BatchSolvedRequest):
    valid_ids = [pid for pid in req.problem_ids if pid in PROBLEMS_BY_ID]
    if not valid_ids:
        raise HTTPException(status_code=400, detail="No valid problem IDs provided")
    return {"progress": batch_mark_solved(valid_ids, req.solved), "updated": len(valid_ids)}


@app.get("/api/progress/export")
def export_progress():
    return load_progress()


@app.post("/api/progress/import")
def import_progress(req: ImportProgressRequest):
    return {"progress": import_progress_data(req.data, merge=req.merge)}


@app.post("/api/reset")
def reset_progress():
    return {"progress": save_progress(_default_state())}


app.mount("/static", StaticFiles(directory=STATIC_DIR), name="static")
