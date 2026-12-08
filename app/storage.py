import json
import os
from datetime import datetime, timezone
from threading import Lock
from typing import Any, Dict


DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(__file__)), "data")
PROGRESS_FILE = os.path.join(DATA_DIR, "progress.json")
_LOCK = Lock()


def _default_state() -> Dict[str, Any]:
    return {
        "solved": {},       # problem_id -> {"solved_at": iso, "attempts": int, "best_ms": float}
        "drafts": {},       # problem_id -> code string
        "bookmarks": [],    # list of problem_id
        "notes": {},        # problem_id -> note string
        "sprint_start": datetime.now(timezone.utc).date().isoformat(),
    }


def load_progress() -> Dict[str, Any]:
    with _LOCK:
        os.makedirs(DATA_DIR, exist_ok=True)
        if not os.path.exists(PROGRESS_FILE):
            state = _default_state()
            with open(PROGRESS_FILE, "w", encoding="utf-8") as f:
                json.dump(state, f, indent=2, ensure_ascii=False)
            return state
        try:
            with open(PROGRESS_FILE, "r", encoding="utf-8") as f:
                data = json.load(f)
            base = _default_state()
            base.update(data)
            return base
        except Exception:
            return _default_state()


def save_progress(state: Dict[str, Any]) -> Dict[str, Any]:
    with _LOCK:
        os.makedirs(DATA_DIR, exist_ok=True)
        with open(PROGRESS_FILE, "w", encoding="utf-8") as f:
            json.dump(state, f, indent=2, ensure_ascii=False)
        return state


def mark_attempt(problem_id: str, passed: bool, elapsed_ms: float, code: str) -> Dict[str, Any]:
    state = load_progress()
    state["drafts"][problem_id] = code
    prev = state["solved"].get(problem_id, {"attempts": 0, "solved": False})
    attempts = prev.get("attempts", 0) + 1
    if passed:
        best_ms = prev.get("best_ms")
        if best_ms is None or elapsed_ms < best_ms:
            best_ms = elapsed_ms
        state["solved"][problem_id] = {
            "solved": True,
            "attempts": attempts,
            "best_ms": best_ms,
            "solved_at": datetime.now(timezone.utc).isoformat(),
        }
    else:
        state["solved"][problem_id] = {
            "solved": prev.get("solved", False),
            "attempts": attempts,
            "best_ms": prev.get("best_ms"),
            "solved_at": prev.get("solved_at"),
        }
    return save_progress(state)


def save_draft(problem_id: str, code: str) -> Dict[str, Any]:
    state = load_progress()
    state["drafts"][problem_id] = code
    return save_progress(state)


def toggle_bookmark(problem_id: str) -> Dict[str, Any]:
    state = load_progress()
    bms = state.get("bookmarks", [])
    if problem_id in bms:
        bms.remove(problem_id)
    else:
        bms.append(problem_id)
    state["bookmarks"] = bms
    return save_progress(state)


def save_note(problem_id: str, note: str) -> Dict[str, Any]:
    state = load_progress()
    state["notes"][problem_id] = note
    return save_progress(state)


def set_solved_status(problem_id: str, solved: bool) -> Dict[str, Any]:
    return batch_mark_solved([problem_id], solved=solved)


def batch_mark_solved(problem_ids: list[str], solved: bool = True) -> Dict[str, Any]:
    state = load_progress()
    now_iso = datetime.now(timezone.utc).isoformat()
    for pid in problem_ids:
        prev = state["solved"].get(pid, {"attempts": 0, "solved": False})
        if solved:
            state["solved"][pid] = {
                "solved": True,
                "attempts": prev.get("attempts", 0),
                "best_ms": prev.get("best_ms"),
                "solved_at": prev.get("solved_at") or now_iso,
                "source": prev.get("source") or "manual",
            }
        else:
            if prev.get("attempts", 0) > 0:
                state["solved"][pid] = {
                    "solved": False,
                    "attempts": prev.get("attempts", 0),
                    "best_ms": prev.get("best_ms"),
                    "solved_at": None,
                }
            else:
                state["solved"].pop(pid, None)
    return save_progress(state)


def import_progress_data(payload: Dict[str, Any], merge: bool = True) -> Dict[str, Any]:
    if not merge:
        base = _default_state()
    else:
        base = load_progress()

    if isinstance(payload.get("solved"), dict):
        for pid, entry in payload["solved"].items():
            if isinstance(entry, dict) and entry.get("solved"):
                prev = base["solved"].get(pid, {})
                base["solved"][pid] = {
                    "solved": True,
                    "attempts": max(int(prev.get("attempts", 0)), int(entry.get("attempts", 0))),
                    "best_ms": entry.get("best_ms") if prev.get("best_ms") is None else prev.get("best_ms"),
                    "solved_at": entry.get("solved_at") or prev.get("solved_at") or datetime.now(timezone.utc).isoformat(),
                    "source": entry.get("source") or prev.get("source") or "imported",
                }
    if isinstance(payload.get("drafts"), dict):
        for pid, code in payload["drafts"].items():
            if isinstance(code, str):
                base["drafts"][pid] = code
    if isinstance(payload.get("notes"), dict):
        for pid, note in payload["notes"].items():
            if isinstance(note, str):
                base["notes"][pid] = note
    if isinstance(payload.get("bookmarks"), list):
        existing = list(base.get("bookmarks", []))
        for pid in payload["bookmarks"]:
            if isinstance(pid, str) and pid not in existing:
                existing.append(pid)
        base["bookmarks"] = existing
    if isinstance(payload.get("sprint_start"), str) and not merge:
        base["sprint_start"] = payload["sprint_start"]

    return save_progress(base)

