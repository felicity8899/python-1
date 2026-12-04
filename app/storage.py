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
