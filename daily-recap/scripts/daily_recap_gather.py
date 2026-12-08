#!/usr/bin/env python3
"""Read-only digest of what happened in the daily-recap window.

Stdout is injected into the daily-recap cron prompt. Empty of secrets on
purpose: titles, user-prompt excerpts, kanban titles, other job names.
"""

from __future__ import annotations

import json
import os
import sqlite3
import sys
from datetime import datetime, time, timedelta
from pathlib import Path
from zoneinfo import ZoneInfo

ZONE = ZoneInfo("Asia/Ho_Chi_Minh")
SKIP_SOURCES = {"cron", "kanban", "tool", "webhook", "push"}
OPEN_TOUCHED = {"running", "review", "blocked"}
UNTOUCHED = {"todo", "ready", "triage", "scheduled"}
MAX_SESSIONS = 12
MAX_PROMPTS = 6
PROMPT_CHARS = 280
TOTAL_CHARS = 7000


def hermes_home() -> Path:
    return Path(os.environ.get("HERMES_HOME", Path.home() / ".hermes")).expanduser()


def clip(text: str, limit: int) -> str:
    flat = " ".join(text.split())
    if len(flat) <= limit:
        return flat
    return flat[: limit - 1].rstrip() + "…"


def text_of(content, limit: int = PROMPT_CHARS) -> str:
    if content is None:
        return ""
    if isinstance(content, str):
        raw = content.strip()
        if raw[:1] in "[{":
            try:
                return text_of(json.loads(raw), limit)
            except json.JSONDecodeError:
                pass
        return clip(raw, limit)
    if isinstance(content, list):
        parts = [text_of(item, limit) for item in content]
        return clip(" ".join(p for p in parts if p), limit)
    if isinstance(content, dict):
        for key in ("text", "content", "prompt"):
            if key in content and content[key]:
                return text_of(content[key], limit)
        return ""
    return clip(str(content), limit)


def epoch(value) -> float | None:
    if value is None:
        return None
    try:
        number = float(value)
    except (TypeError, ValueError):
        return None
    if number > 1e12:
        number /= 1000.0
    return number


def in_window(value, start: float, end: float) -> bool:
    stamp = epoch(value)
    return stamp is not None and start <= stamp < end


def connect_ro(path: Path) -> sqlite3.Connection | None:
    if not path.is_file():
        return None
    # URI mode=ro cannot open a WAL database that has no -shm yet.
    conn = sqlite3.connect(path, timeout=2)
    conn.execute("PRAGMA query_only = ON")
    conn.row_factory = sqlite3.Row
    return conn


def window(mode: str, now: datetime) -> tuple[str, str, datetime, datetime]:
    today = now.date()
    midnight = datetime.combine(today, time(0, 0), tzinfo=ZONE)
    if mode == "dong":
        start = midnight - timedelta(days=1)
        end = midnight
        return "dong-ngay", "Đóng ngày", start, end
    if mode == "giua":
        return "giua-ngay", "Giữa ngày", midnight, now
    # Cron catch-up shortly after midnight still belongs to the close.
    if now.hour < 3:
        start = midnight - timedelta(days=1)
        return "dong-ngay", "Đóng ngày", start, midnight
    return "giua-ngay", "Giữa ngày", midnight, now


def label_date(moment: datetime) -> str:
    return f"{moment.day} thg {moment.month}"


def resolve_mode(argv: list[str]) -> str:
    env = os.environ.get("DAILY_RECAP_MODE", "").strip().lower()
    arg = argv[1].strip().lower() if len(argv) > 1 else ""
    picked = arg or env
    if picked in {"dong", "dong-ngay", "close"}:
        return "dong"
    if picked in {"giua", "giua-ngay", "mid"}:
        return "giua"
    return "auto"


def sessions_block(home: Path, start: float, end: float) -> tuple[list[str], bool]:
    self_id = os.environ.get("HERMES_SESSION_ID", "")
    conn = connect_ro(home / "state.db")
    if conn is None:
        return ["(không có state.db)"], False
    try:
        rows = conn.execute(
            """
            SELECT id, source, title, cwd, last_activity_at, started_at
            FROM sessions
            WHERE COALESCE(hidden, 0) = 0
              AND COALESCE(archived, 0) = 0
              AND COALESCE(last_activity_at, started_at) >= ?
              AND COALESCE(last_activity_at, started_at) < ?
            ORDER BY COALESCE(last_activity_at, started_at) DESC
            LIMIT 40
            """,
            (start, end),
        ).fetchall()
    except sqlite3.Error as exc:
        return [f"gather_error: sessions {exc}"], False
    lines: list[str] = []
    for row in rows:
        if row["id"] == self_id or (row["source"] or "") in SKIP_SOURCES:
            continue
        prompts = conn.execute(
            """
            SELECT content FROM messages
            WHERE session_id = ? AND role = 'user' AND COALESCE(active, 1) = 1
              AND timestamp >= ? AND timestamp < ?
            ORDER BY timestamp
            LIMIT ?
            """,
            (row["id"], start, end, MAX_PROMPTS),
        ).fetchall()
        excerpts = []
        for prompt in prompts:
            text = text_of(prompt["content"])
            if text and "daily-recap gather" not in text:
                excerpts.append(text)
        if not excerpts:
            continue
        title = clip(row["title"] or "(không tiêu đề)", 80)
        where = Path(row["cwd"]).name if row["cwd"] else ""
        place = f" · {where}" if where else ""
        lines.append(f"- [{row['source']}] {title}{place}")
        for excerpt in excerpts:
            lines.append(f"  - {excerpt}")
        if len([line for line in lines if line.startswith("- [")]) >= MAX_SESSIONS:
            break
    conn.close()
    return lines, bool(lines)


def kanban_block(home: Path, start: float, end: float) -> tuple[list[str], bool]:
    conn = connect_ro(home / "kanban.db")
    if conn is None:
        return ["(không có board)"], False
    try:
        rows = conn.execute(
            """
            SELECT title, status, created_at, started_at, completed_at, last_heartbeat_at
            FROM tasks
            WHERE COALESCE(status, '') != 'archived'
            """
        ).fetchall()
    except sqlite3.Error as exc:
        return [f"gather_error: kanban {exc}"], False
    finally:
        conn.close()
    lines: list[str] = []
    any_row = False
    for row in rows:
        touched = any(
            in_window(row[column], start, end)
            for column in ("created_at", "started_at", "completed_at", "last_heartbeat_at")
        )
        status = row["status"] or ""
        title = clip(row["title"] or "(không tiêu đề)", 100)
        if status == "done" and in_window(row["completed_at"], start, end):
            lines.append(f"- done: {title}")
            any_row = True
        elif status in OPEN_TOUCHED and touched:
            lines.append(f"- {status}: {title}")
            any_row = True
        elif status in UNTOUCHED and in_window(row["created_at"], start, end):
            lines.append(f"- untouched: {title}")
            any_row = True
    return lines, any_row


def cron_block(home: Path, start: float, end: float) -> tuple[list[str], bool]:
    names: dict[str, str] = {}
    jobs_path = home / "cron" / "jobs.json"
    if jobs_path.exists():
        try:
            payload = json.loads(jobs_path.read_text())
        except json.JSONDecodeError:
            payload = []
        jobs = payload.get("jobs", payload) if isinstance(payload, dict) else payload
        if isinstance(jobs, list):
            for job in jobs:
                if not isinstance(job, dict):
                    continue
                name = str(job.get("name") or "")
                if name.lower().startswith("daily recap"):
                    continue
                job_id = str(job.get("id") or "")
                if job_id:
                    names[job_id] = name or job_id
    output = home / "cron" / "output"
    lines: list[str] = []
    if not output.exists():
        return lines, False
    for path in sorted(output.glob("*/*")):
        if not path.is_file():
            continue
        try:
            stamp = path.stat().st_mtime
        except OSError:
            continue
        if not (start <= stamp < end):
            continue
        job_id = path.parent.name
        if job_id not in names and jobs_path.exists():
            continue
        label = names.get(job_id, job_id)
        fired = datetime.fromtimestamp(stamp, tz=ZONE).strftime("%H:%M")
        lines.append(f"- {label} lúc {fired}")
    return lines, bool(lines)


def main(argv: list[str] | None = None) -> int:
    argv = list(sys.argv if argv is None else argv)
    now = datetime.now(ZONE)
    mode_name, title, start_dt, end_dt = window(resolve_mode(argv), now)
    start, end = start_dt.timestamp(), end_dt.timestamp()
    home = hermes_home()
    try:
        session_lines, session_hit = sessions_block(home, start, end)
        kanban_lines, kanban_hit = kanban_block(home, start, end)
        cron_lines, cron_hit = cron_block(home, start, end)
    except sqlite3.OperationalError as exc:
        print(f"gather_error: {exc}")
        return 0
    empty = not (session_hit or kanban_hit or cron_hit)
    shown = start_dt if mode_name == "dong-ngay" else now
    parts = [
        "# daily-recap gather",
        f"mode: {mode_name}",
        f"title: {title}",
        f"label_date: {label_date(shown)}",
        f"window: {start_dt.isoformat(timespec='minutes')} → {end_dt.isoformat(timespec='minutes')}",
        f"empty: {'yes' if empty else 'no'}",
        "",
        "## sessions",
        *(session_lines or ["(trống)"]),
        "",
        "## kanban",
        *(kanban_lines or ["(trống)"]),
        "",
        "## cron",
        *(cron_lines or ["(trống)"]),
        "",
    ]
    text = "\n".join(parts)
    if len(text) > TOTAL_CHARS:
        text = text[: TOTAL_CHARS - 1].rstrip() + "…"
    sys.stdout.write(text)
    if not text.endswith("\n"):
        sys.stdout.write("\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
