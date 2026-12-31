#!/usr/bin/env python3
"""Mailu Cloud Notes core engine (SiYuan-inspired lightweight multi-user workspace).

Features:
- Isolated SQLite WAL + FTS5 trigram DB (/opt/mail-control/notes.db)
- 3-tier access control: per-mailbox override > per-domain policy > global default (off)
- Per-mailbox & global storage quotas + host disk safety floor
- Multi-level notebooks & document tree (Markdown / Code Snippet / HTML Live Sandbox)
- Auto-saved revisions, trash/restore, single & batch delete
- File vault backed by pluggable Local / S3-compatible / WebDAV storage + live migration
- Portable ZIP export/import + direct Google Drive backup/restore & scheduler
"""
import base64
import datetime
import hashlib
import io
import json
import logging
import mimetypes
import os
import re
import secrets
import sqlite3
import tempfile
import threading
import time
import zipfile
from contextlib import contextmanager
from pathlib import Path

import notes_storage as ns

NOTES_DB_PATH = Path(os.environ.get("MAIL_NOTES_DB", "/opt/mail-control/notes.db"))
MAILU_DB_PATH = Path(os.environ.get("MAIL_CONTROL_DB", "/opt/mailu/data/data/main.db"))
EMAIL_RE = re.compile(r"^[^\s@]+@[^\s@]+\.[^\s@]+$")
DOMAIN_RE = re.compile(r"^[a-z0-9](?:[a-z0-9.-]{0,251}[a-z0-9])?$")
SAFE_INLINE_MIMES = {
    "image/png", "image/jpeg", "image/gif", "image/webp", "image/bmp", "image/avif",
    "text/plain", "application/pdf",
}

_DB_LOCK = threading.RLock()
_SCHEMA_READY = False
_HAS_TRIGRAM = None
_BACKUP_LOCK = threading.Lock()
_SCHEDULER_STARTED = False
_STOP_EVENT = threading.Event()


def _now() -> float:
    return time.time()


def _connect() -> sqlite3.Connection:
    global _SCHEMA_READY, _HAS_TRIGRAM
    NOTES_DB_PATH.parent.mkdir(parents=True, exist_ok=True)
    db = sqlite3.connect(NOTES_DB_PATH, timeout=15, check_same_thread=False)
    db.row_factory = sqlite3.Row
    db.execute("PRAGMA busy_timeout=10000")
    db.execute("PRAGMA journal_mode=WAL")
    db.execute("PRAGMA synchronous=NORMAL")
    db.execute("PRAGMA temp_store=MEMORY")
    db.execute("PRAGMA cache_size=-16384")
    db.execute("PRAGMA foreign_keys=ON")
    if not _SCHEMA_READY:
        with _DB_LOCK:
            if not _SCHEMA_READY:
                _init_schema(db)
                _SCHEMA_READY = True
    return db


@contextmanager
def notes_db():
    db = _connect()
    try:
        yield db
    finally:
        db.close()


def _init_schema(db: sqlite3.Connection):
    global _HAS_TRIGRAM
    db.executescript(
        """
        CREATE TABLE IF NOT EXISTS notes_settings (
            key TEXT PRIMARY KEY,
            value TEXT NOT NULL
        );
        CREATE TABLE IF NOT EXISTS notes_domain_policies (
            domain TEXT PRIMARY KEY,
            enabled INTEGER NOT NULL DEFAULT 0,
            quota_mb INTEGER NOT NULL DEFAULT 50,
            max_file_mb INTEGER NOT NULL DEFAULT 10,
            updated_at REAL NOT NULL DEFAULT 0
        );
        CREATE TABLE IF NOT EXISTS notes_user_policies (
            mailbox TEXT PRIMARY KEY,
            enabled INTEGER,
            quota_mb INTEGER,
            max_file_mb INTEGER,
            note TEXT NOT NULL DEFAULT '',
            updated_at REAL NOT NULL DEFAULT 0
        );
        CREATE TABLE IF NOT EXISTS notebooks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            owner TEXT NOT NULL,
            name TEXT NOT NULL,
            icon TEXT NOT NULL DEFAULT 'folder',
            color TEXT NOT NULL DEFAULT '#3c68cb',
            sort_order INTEGER NOT NULL DEFAULT 0,
            created_at REAL NOT NULL,
            updated_at REAL NOT NULL
        );
        CREATE INDEX IF NOT EXISTS idx_notebooks_owner ON notebooks(owner, sort_order, id);

        CREATE TABLE IF NOT EXISTS notes (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            owner TEXT NOT NULL,
            notebook_id INTEGER,
            parent_id INTEGER,
            title TEXT NOT NULL DEFAULT '未命名文档',
            doc_type TEXT NOT NULL DEFAULT 'markdown',
            language TEXT NOT NULL DEFAULT 'plaintext',
            content TEXT NOT NULL DEFAULT '',
            tags TEXT NOT NULL DEFAULT '',
            pinned INTEGER NOT NULL DEFAULT 0,
            locked INTEGER NOT NULL DEFAULT 0,
            trashed INTEGER NOT NULL DEFAULT 0,
            trashed_at REAL,
            sort_order INTEGER NOT NULL DEFAULT 0,
            created_at REAL NOT NULL,
            updated_at REAL NOT NULL,
            FOREIGN KEY(notebook_id) REFERENCES notebooks(id) ON DELETE SET NULL
        );
        CREATE INDEX IF NOT EXISTS idx_notes_owner_trash ON notes(owner, trashed, pinned DESC, updated_at DESC);
        CREATE INDEX IF NOT EXISTS idx_notes_notebook ON notes(owner, notebook_id, parent_id);

        CREATE TABLE IF NOT EXISTS note_revisions (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            note_id INTEGER NOT NULL,
            owner TEXT NOT NULL,
            title TEXT NOT NULL DEFAULT '',
            doc_type TEXT NOT NULL DEFAULT 'markdown',
            language TEXT NOT NULL DEFAULT 'plaintext',
            content TEXT NOT NULL DEFAULT '',
            created_at REAL NOT NULL,
            FOREIGN KEY(note_id) REFERENCES notes(id) ON DELETE CASCADE
        );
        CREATE INDEX IF NOT EXISTS idx_revisions_note ON note_revisions(note_id, id DESC);

        CREATE TABLE IF NOT EXISTS note_files (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            owner TEXT NOT NULL,
            note_id INTEGER,
            filename TEXT NOT NULL,
            content_type TEXT NOT NULL DEFAULT 'application/octet-stream',
            size INTEGER NOT NULL DEFAULT 0,
            sha256 TEXT NOT NULL DEFAULT '',
            storage_backend TEXT NOT NULL DEFAULT 'local',
            storage_key TEXT NOT NULL UNIQUE,
            created_at REAL NOT NULL,
            FOREIGN KEY(note_id) REFERENCES notes(id) ON DELETE SET NULL
        );
        CREATE INDEX IF NOT EXISTS idx_files_owner ON note_files(owner, created_at DESC);
        CREATE INDEX IF NOT EXISTS idx_files_note ON note_files(owner, note_id);
        """
    )
    defaults = {
        "default_enabled": "0",
        "default_quota_mb": "50",
        "default_max_file_mb": "10",
    }
    for k, v in defaults.items():
        db.execute("INSERT OR IGNORE INTO notes_settings(key, value) VALUES (?, ?)", (k, v))

    # Safe idempotent schema migration for existing DBs (add cloud-synced locked flag)
    note_cols = {r[1] for r in db.execute("PRAGMA table_info(notes)").fetchall()}
    if "locked" not in note_cols:
        db.execute("ALTER TABLE notes ADD COLUMN locked INTEGER NOT NULL DEFAULT 0")

    if _HAS_TRIGRAM is None:
        try:
            db.execute(
                "CREATE VIRTUAL TABLE IF NOT EXISTS notes_fts USING fts5("
                "title, content, tags, content='notes', content_rowid='id', tokenize='trigram')"
            )
            db.executescript(
                """
                CREATE TRIGGER IF NOT EXISTS notes_ai AFTER INSERT ON notes BEGIN
                    INSERT INTO notes_fts(rowid, title, content, tags) VALUES (new.id, new.title, new.content, new.tags);
                END;
                CREATE TRIGGER IF NOT EXISTS notes_ad AFTER DELETE ON notes BEGIN
                    INSERT INTO notes_fts(notes_fts, rowid, title, content, tags) VALUES ('delete', old.id, old.title, old.content, old.tags);
                END;
                CREATE TRIGGER IF NOT EXISTS notes_au AFTER UPDATE OF title, content, tags ON notes BEGIN
                    INSERT INTO notes_fts(notes_fts, rowid, title, content, tags) VALUES ('delete', old.id, old.title, old.content, old.tags);
                    INSERT INTO notes_fts(rowid, title, content, tags) VALUES (new.id, new.title, new.content, new.tags);
                END;
                """
            )
            _HAS_TRIGRAM = True
        except sqlite3.OperationalError:
            _HAS_TRIGRAM = False
    db.commit()
    try:
        NOTES_DB_PATH.chmod(0o600)
    except OSError:
        pass


# ---------------------------------------------------------------------------
# Mailu User / Domain Directory Helpers & 3-Tier Access Resolution
# ---------------------------------------------------------------------------
def _mailu_domains_and_users():
    domains = []
    users = []
    if MAILU_DB_PATH.is_file():
        con = sqlite3.connect(f"file:{MAILU_DB_PATH}?mode=ro", uri=True, timeout=5)
        try:
            domains = [r[0].lower() for r in con.execute("SELECT name FROM domain ORDER BY name").fetchall() if r[0]]
            for email_addr, dom, enabled, is_admin, displayed_name in con.execute(
                "SELECT email, domain_name, enabled, global_admin, displayed_name FROM user ORDER BY email"
            ).fetchall():
                if email_addr:
                    users.append({
                        "email": email_addr.lower(),
                        "domain": (dom or email_addr.rsplit("@", 1)[-1]).lower(),
                        "enabled": bool(enabled),
                        "global_admin": bool(is_admin),
                        "displayed_name": displayed_name or "",
                    })
        finally:
            con.close()
    return domains, users


def get_global_policy() -> dict:
    with notes_db() as db:
        rows = dict(db.execute("SELECT key, value FROM notes_settings").fetchall())
    return {
        "default_enabled": rows.get("default_enabled", "0") == "1",
        "default_quota_mb": max(5, int(rows.get("default_quota_mb", "50") or 50)),
        "default_max_file_mb": max(1, int(rows.get("default_max_file_mb", "10") or 10)),
    }


def save_global_policy(payload: dict) -> dict:
    if not isinstance(payload, dict):
        raise ValueError("参数无效")
    cur = get_global_policy()
    if "default_enabled" in payload:
        cur["default_enabled"] = bool(payload["default_enabled"])
    if "default_quota_mb" in payload:
        v = int(payload["default_quota_mb"])
        if not 5 <= v <= 102400:
            raise ValueError("默认单邮箱配额必须在 5 MB – 100 GB 之间")
        cur["default_quota_mb"] = v
    if "default_max_file_mb" in payload:
        v = int(payload["default_max_file_mb"])
        if not 1 <= v <= 200:
            raise ValueError("默认单文件上限必须在 1 – 200 MB 之间")
        cur["default_max_file_mb"] = v
    with _DB_LOCK, notes_db() as db:
        with db:
            db.execute("INSERT OR REPLACE INTO notes_settings(key, value) VALUES ('default_enabled', ?)", ("1" if cur["default_enabled"] else "0",))
            db.execute("INSERT OR REPLACE INTO notes_settings(key, value) VALUES ('default_quota_mb', ?)", (str(cur["default_quota_mb"]),))
            db.execute("INSERT OR REPLACE INTO notes_settings(key, value) VALUES ('default_max_file_mb', ?)", (str(cur["default_max_file_mb"]),))
    return cur


def resolve_user_access(mailbox: str) -> dict:
    box = str(mailbox or "").strip().lower()
    if not EMAIL_RE.fullmatch(box):
        return {"allowed": False, "reason": "未登录有效邮箱账号"}
    domains, users = _mailu_domains_and_users()
    uinfo = next((u for u in users if u["email"] == box), None)
    if not uinfo or not uinfo["enabled"]:
        return {"allowed": False, "reason": "邮箱账号不存在或已停用"}
    dom = uinfo["domain"]
    gpol = get_global_policy()

    with notes_db() as db:
        drow = db.execute("SELECT enabled, quota_mb, max_file_mb FROM notes_domain_policies WHERE domain = ?", (dom,)).fetchone()
        urow = db.execute("SELECT enabled, quota_mb, max_file_mb FROM notes_user_policies WHERE mailbox = ?", (box,)).fetchone()
        stats = db.execute(
            "SELECT COUNT(*), COALESCE(SUM(LENGTH(content)), 0) FROM notes WHERE owner = ?",
            (box,),
        ).fetchone()
        fstats = db.execute(
            "SELECT COUNT(*), COALESCE(SUM(size), 0) FROM note_files WHERE owner = ?",
            (box,),
        ).fetchone()

    enabled = gpol["default_enabled"]
    quota_mb = gpol["default_quota_mb"]
    max_file_mb = gpol["default_max_file_mb"]
    source = "global"

    if drow is not None:
        enabled = bool(drow["enabled"])
        quota_mb = int(drow["quota_mb"])
        max_file_mb = int(drow["max_file_mb"])
        source = "domain"

    if urow is not None:
        if urow["enabled"] is not None:
            enabled = bool(urow["enabled"])
            source = "user"
        if urow["quota_mb"] is not None:
            quota_mb = int(urow["quota_mb"])
        if urow["max_file_mb"] is not None:
            max_file_mb = int(urow["max_file_mb"])

    used_bytes = int(stats[1] or 0) + int(fstats[1] or 0)
    quota_bytes = quota_mb * 1024 * 1024
    return {
        "allowed": bool(enabled),
        "mailbox": box,
        "domain": dom,
        "displayed_name": uinfo["displayed_name"],
        "is_admin": uinfo["global_admin"],
        "policy_source": source,
        "quota_mb": quota_mb,
        "quota_bytes": quota_bytes,
        "max_file_mb": max_file_mb,
        "max_file_bytes": max_file_mb * 1024 * 1024,
        "used_bytes": used_bytes,
        "notes_count": int(stats[0] or 0),
        "files_count": int(fstats[0] or 0),
        "storage_backend": ns.load_storage_config(mask_secrets=False).get("backend", "local"),
        "reason": "" if enabled else "当前邮箱尚未开启云笔记权限，请联系邮局管理员在后台为你或所在域名开通",
    }


def _check_user_quota(mailbox: str, extra_bytes: int):
    acc = resolve_user_access(mailbox)
    if not acc["allowed"]:
        raise PermissionError(acc["reason"])
    if extra_bytes > acc["max_file_bytes"]:
        raise ValueError(f"单个文件不能超过 {acc['max_file_mb']} MB")
    if acc["used_bytes"] + extra_bytes > acc["quota_bytes"]:
        raise ValueError(f"个人云笔记空间不足（已用 {acc['used_bytes'] / 1048576:.1f} MB / 上限 {acc['quota_mb']} MB）")

    scfg = ns.load_storage_config(mask_secrets=False)
    max_total_bytes = int(scfg.get("max_total_mb", 1024)) * 1024 * 1024
    with notes_db() as db:
        total_notes = int(db.execute("SELECT COALESCE(SUM(LENGTH(content)), 0) FROM notes").fetchone()[0] or 0)
        total_files = int(db.execute("SELECT COALESCE(SUM(size), 0) FROM note_files").fetchone()[0] or 0)
    if total_notes + total_files + extra_bytes > max_total_bytes:
        raise ValueError(f"全站云笔记总空间已达上限（{scfg.get('max_total_mb', 1024)} MB），请联系管理员扩容或迁移至远端存储")


# ---------------------------------------------------------------------------
# User Workspace CRUD: Notebooks, Notes, Revisions, Trash, Files
# ---------------------------------------------------------------------------
def _ensure_default_notebook(owner: str, db: sqlite3.Connection) -> int:
    row = db.execute("SELECT id FROM notebooks WHERE owner = ? ORDER BY sort_order, id LIMIT 1", (owner,)).fetchone()
    if row:
        return int(row["id"])
    ts = _now()
    cur = db.execute(
        "INSERT INTO notebooks(owner, name, icon, color, sort_order, created_at, updated_at) VALUES (?, '默认笔记本', 'book', '#3c68cb', 0, ?, ?)",
        (owner, ts, ts),
    )
    nb_id = int(cur.lastrowid)
    # Seed a clean welcome guide note on first open
    welcome_md = (
        "# 欢迎使用 Mailu 云笔记\n\n"
        "这是一个专属于你邮箱账号的轻量化知识库与代码工作空间，支持：\n\n"
        "- **Markdown 笔记**：支持大纲标题、列表、表格、待办、拖拽/粘贴图片\n"
        "- **代码片段模式**：支持 Python / JS / HTML / CSS / Bash / SQL / JSON / Nginx 等语言与一键复制\n"
        "- **HTML 实时沙盒预览**：左侧编辑 HTML/CSS，右侧实时渲染（桌面/移动端视口切换，严格沙盒隔离防 XSS）\n"
        "- **文件盒与全量导出**：随时保存常用文件，并支持一键导出标准 Markdown + 附件归档包\n"
    )
    db.execute(
        "INSERT INTO notes(owner, notebook_id, parent_id, title, doc_type, language, content, tags, pinned, trashed, sort_order, created_at, updated_at) "
        "VALUES (?, ?, NULL, '快速上手指南', 'markdown', 'markdown', ?, '指南', 1, 0, 0, ?, ?)",
        (owner, nb_id, welcome_md, ts, ts),
    )
    db.commit()
    return nb_id


def user_bootstrap(owner: str) -> dict:
    acc = resolve_user_access(owner)
    if not acc["allowed"]:
        raise PermissionError(acc["reason"])
    with _DB_LOCK, notes_db() as db:
        _ensure_default_notebook(owner, db)
        nbs = [dict(r) for r in db.execute(
            "SELECT id, name, icon, color, sort_order, created_at, updated_at FROM notebooks WHERE owner = ? ORDER BY sort_order, id",
            (owner,),
        ).fetchall()]
        notes = [dict(r) for r in db.execute(
            "SELECT id, notebook_id, parent_id, title, doc_type, language, tags, pinned, locked, trashed, trashed_at, "
            "sort_order, LENGTH(content) AS content_len, created_at, updated_at "
            "FROM notes WHERE owner = ? ORDER BY pinned DESC, updated_at DESC",
            (owner,),
        ).fetchall()]
        files = [dict(r) for r in db.execute(
            "SELECT id, note_id, filename, content_type, size, storage_backend, created_at "
            "FROM note_files WHERE owner = ? ORDER BY created_at DESC LIMIT 300",
            (owner,),
        ).fetchall()]
    tags = {}
    for n in notes:
        if n["trashed"]:
            continue
        for t in [x.strip() for x in str(n["tags"] or "").split(",") if x.strip()]:
            tags[t] = tags.get(t, 0) + 1
    return {
        "ok": True,
        "access": acc,
        "notebooks": nbs,
        "notes": notes,
        "files": files,
        "tags": [{"name": k, "count": v} for k, v in sorted(tags.items(), key=lambda x: (-x[1], x[0]))],
    }


def list_user_notes(owner: str, q: str = "", notebook_id=None, doc_type: str = "", tag: str = "", trashed: bool = False) -> dict:
    acc = resolve_user_access(owner)
    if not acc["allowed"]:
        raise PermissionError(acc["reason"])
    clauses = ["owner = ?", "trashed = ?"]
    params = [owner, 1 if trashed else 0]
    if notebook_id not in (None, "", "all"):
        clauses.append("notebook_id = ?")
        params.append(int(notebook_id))
    if doc_type in {"markdown", "code", "html"}:
        clauses.append("doc_type = ?")
        params.append(doc_type)
    if tag:
        clauses.append("(',' || REPLACE(tags, ' ', '') || ',' LIKE ?)")
        params.append(f"%,{tag.strip()},%")
    q = str(q or "").strip()
    if q:
        if _HAS_TRIGRAM and len(q) >= 3:
            fts_q = '"' + q.replace('"', '""') + '"'
            clauses.append("id IN (SELECT rowid FROM notes_fts WHERE notes_fts MATCH ?)")
            params.append(fts_q)
        else:
            clauses.append("(INSTR(LOWER(title), ?) > 0 OR INSTR(LOWER(content), ?) > 0 OR INSTR(LOWER(tags), ?) > 0)")
            ql = q.lower()
            params.extend([ql, ql, ql])
    where = " WHERE " + " AND ".join(clauses)
    with notes_db() as db:
        rows = [dict(r) for r in db.execute(
            f"SELECT id, notebook_id, parent_id, title, doc_type, language, tags, pinned, locked, trashed, trashed_at, "
            f"SUBSTR(content, 1, 160) AS snippet, LENGTH(content) AS content_len, created_at, updated_at "
            f"FROM notes{where} ORDER BY pinned DESC, updated_at DESC LIMIT 500",
            params,
        ).fetchall()]
    return {"ok": True, "notes": rows}


def create_notebook(owner: str, payload: dict) -> dict:
    acc = resolve_user_access(owner)
    if not acc["allowed"]:
        raise PermissionError(acc["reason"])
    name = str(payload.get("name") or "").strip()[:80]
    if not name:
        raise ValueError("笔记本名称不能为空")
    icon = str(payload.get("icon") or "book").strip()[:32]
    color = str(payload.get("color") or "#3c68cb").strip()[:16]
    ts = _now()
    with _DB_LOCK, notes_db() as db:
        with db:
            cur = db.execute(
                "INSERT INTO notebooks(owner, name, icon, color, sort_order, created_at, updated_at) VALUES (?, ?, ?, ?, 0, ?, ?)",
                (owner, name, icon, color, ts, ts),
            )
            row = dict(db.execute("SELECT * FROM notebooks WHERE id = ?", (cur.lastrowid,)).fetchone())
    return {"ok": True, "notebook": row}


def update_notebook(owner: str, nb_id: int, payload: dict) -> dict:
    acc = resolve_user_access(owner)
    if not acc["allowed"]:
        raise PermissionError(acc["reason"])
    name = str(payload.get("name") or "").strip()[:80]
    if not name:
        raise ValueError("笔记本名称不能为空")
    color = str(payload.get("color") or "#3c68cb").strip()[:16]
    with _DB_LOCK, notes_db() as db:
        with db:
            cur = db.execute(
                "UPDATE notebooks SET name = ?, color = ?, updated_at = ? WHERE id = ? AND owner = ?",
                (name, color, _now(), int(nb_id), owner),
            )
            if not cur.rowcount:
                raise ValueError("笔记本不存在")
            row = dict(db.execute("SELECT * FROM notebooks WHERE id = ?", (int(nb_id),)).fetchone())
    return {"ok": True, "notebook": row}


def delete_notebook(owner: str, nb_id: int) -> dict:
    acc = resolve_user_access(owner)
    if not acc["allowed"]:
        raise PermissionError(acc["reason"])
    with _DB_LOCK, notes_db() as db:
        total_nb = db.execute("SELECT COUNT(*) FROM notebooks WHERE owner = ?", (owner,)).fetchone()[0]
        if total_nb <= 1:
            raise ValueError("至少需要保留一个笔记本")
        fallback = db.execute("SELECT id FROM notebooks WHERE owner = ? AND id != ? ORDER BY sort_order, id LIMIT 1", (owner, int(nb_id))).fetchone()
        with db:
            db.execute("UPDATE notes SET notebook_id = ? WHERE owner = ? AND notebook_id = ?", (fallback["id"], owner, int(nb_id)))
            cur = db.execute("DELETE FROM notebooks WHERE id = ? AND owner = ?", (int(nb_id), owner))
            if not cur.rowcount:
                raise ValueError("笔记本不存在")
    return {"ok": True, "deleted": int(nb_id), "moved_to": int(fallback["id"])}


def create_note(owner: str, payload: dict) -> dict:
    acc = resolve_user_access(owner)
    if not acc["allowed"]:
        raise PermissionError(acc["reason"])
    title = str(payload.get("title") or "未命名文档").strip()[:200] or "未命名文档"
    doc_type = str(payload.get("doc_type") or "markdown").strip().lower()
    if doc_type not in {"markdown", "code", "html"}:
        raise ValueError("文档类型仅支持 markdown、code 或 html")
    default_lang = "html" if doc_type == "html" else ("javascript" if doc_type == "code" else "markdown")
    language = str(payload.get("language") or default_lang).strip().lower()[:32]
    content = str(payload.get("content") or "")
    if len(content.encode("utf-8")) > 4 * 1024 * 1024:
        raise ValueError("单篇文档正文不能超过 4 MB")
    _check_user_quota(owner, len(content.encode("utf-8")))
    tags = ",".join(dict.fromkeys(t.strip()[:24] for t in str(payload.get("tags") or "").replace("，", ",").split(",") if t.strip()))
    nb_id = payload.get("notebook_id")
    parent_id = payload.get("parent_id")
    ts = _now()
    with _DB_LOCK, notes_db() as db:
        if nb_id in (None, "", 0):
            nb_id = _ensure_default_notebook(owner, db)
        else:
            nb_id = int(nb_id)
            if not db.execute("SELECT 1 FROM notebooks WHERE id = ? AND owner = ?", (nb_id, owner)).fetchone():
                raise ValueError("目标笔记本不存在")
        if parent_id not in (None, "", 0):
            parent_id = int(parent_id)
            p = db.execute("SELECT notebook_id FROM notes WHERE id = ? AND owner = ? AND trashed = 0", (parent_id, owner)).fetchone()
            if not p:
                raise ValueError("父文档不存在")
            nb_id = p["notebook_id"]
        else:
            parent_id = None
        with db:
            cur = db.execute(
                "INSERT INTO notes(owner, notebook_id, parent_id, title, doc_type, language, content, tags, pinned, locked, trashed, sort_order, created_at, updated_at) "
                "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, 0, 0, ?, ?)",
                (owner, nb_id, parent_id, title, doc_type, language, content, tags, 1 if payload.get("pinned") else 0, 1 if payload.get("locked") else 0, ts, ts),
            )
            row = dict(db.execute("SELECT * FROM notes WHERE id = ?", (cur.lastrowid,)).fetchone())
    return {"ok": True, "note": row}


def get_note(owner: str, note_id: int) -> dict:
    acc = resolve_user_access(owner)
    if not acc["allowed"]:
        raise PermissionError(acc["reason"])
    with notes_db() as db:
        row = db.execute("SELECT * FROM notes WHERE id = ? AND owner = ?", (int(note_id), owner)).fetchone()
        if not row:
            raise ValueError("文档不存在或无权访问")
        files = [dict(r) for r in db.execute(
            "SELECT id, note_id, filename, content_type, size, storage_backend, created_at FROM note_files WHERE owner = ? AND note_id = ? ORDER BY created_at DESC",
            (owner, int(note_id)),
        ).fetchall()]
        rev_count = int(db.execute("SELECT COUNT(*) FROM note_revisions WHERE note_id = ? AND owner = ?", (int(note_id), owner)).fetchone()[0] or 0)
        title_str = str(row["title"] or "").strip()
        backlinks = []
        if title_str:
            needle = f"[[{title_str}]]"
            bl_rows = db.execute(
                "SELECT id, title, doc_type, updated_at FROM notes WHERE owner = ? AND trashed = 0 AND id != ? AND INSTR(content, ?) > 0 ORDER BY updated_at DESC LIMIT 30",
                (owner, int(note_id), needle),
            ).fetchall()
            backlinks = [dict(r) for r in bl_rows]
    return {"ok": True, "note": dict(row), "files": files, "revisions_count": rev_count, "backlinks": backlinks}


def get_or_create_daily_note(owner: str, date_str: str = "") -> dict:
    acc = resolve_user_access(owner)
    if not acc["allowed"]:
        raise PermissionError(acc["reason"])
    dstr = str(date_str or "").strip()
    if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", dstr):
        dstr = datetime.datetime.now().strftime("%Y-%m-%d")
    ts = _now()
    with _DB_LOCK, notes_db() as db:
        nb = db.execute("SELECT id FROM notebooks WHERE owner = ? AND name = '每日日记' LIMIT 1", (owner,)).fetchone()
        if not nb:
            with db:
                cur = db.execute(
                    "INSERT INTO notebooks(owner, name, icon, color, sort_order, created_at, updated_at) VALUES (?, '每日日记', 'calendar', '#10b981', -1, ?, ?)",
                    (owner, ts, ts),
                )
                nb_id = int(cur.lastrowid)
        else:
            nb_id = int(nb["id"])
        existing = db.execute(
            "SELECT * FROM notes WHERE owner = ? AND notebook_id = ? AND title = ? AND trashed = 0 LIMIT 1",
            (owner, nb_id, dstr),
        ).fetchone()
        if existing:
            return {"ok": True, "created": False, "note": dict(existing)}
        tpl = (
            f"# {dstr} 每日记录\n\n"
            "## 今日待办\n- [ ] \n\n"
            "## 思路与代码片段\n\n"
            "## 总结\n"
        )
        _check_user_quota(owner, len(tpl.encode("utf-8")))
        with db:
            cur = db.execute(
                "INSERT INTO notes(owner, notebook_id, parent_id, title, doc_type, language, content, tags, pinned, trashed, sort_order, created_at, updated_at) "
                "VALUES (?, ?, NULL, ?, 'markdown', 'markdown', ?, '日记', 0, 0, 0, ?, ?)",
                (owner, nb_id, dstr, tpl, ts, ts),
            )
            row = dict(db.execute("SELECT * FROM notes WHERE id = ?", (cur.lastrowid,)).fetchone())
    return {"ok": True, "created": True, "note": row}


def update_note(owner: str, note_id: int, payload: dict) -> dict:
    acc = resolve_user_access(owner)
    if not acc["allowed"]:
        raise PermissionError(acc["reason"])
    with _DB_LOCK, notes_db() as db:
        existing = db.execute("SELECT * FROM notes WHERE id = ? AND owner = ?", (int(note_id), owner)).fetchone()
        if not existing:
            raise ValueError("文档不存在或无权修改")

        title = str(payload.get("title", existing["title"]) or "未命名文档").strip()[:200] or "未命名文档"
        doc_type = str(payload.get("doc_type", existing["doc_type"]) or "markdown").strip().lower()
        if doc_type not in {"markdown", "code", "html"}:
            raise ValueError("文档类型无效")
        language = str(payload.get("language", existing["language"]) or "plaintext").strip().lower()[:32]
        content = str(payload.get("content", existing["content"]) if "content" in payload else existing["content"])
        if len(content.encode("utf-8")) > 4 * 1024 * 1024:
            raise ValueError("单篇文档正文不能超过 4 MB")
        delta = max(0, len(content.encode("utf-8")) - len(str(existing["content"] or "").encode("utf-8")))
        if delta > 0:
            _check_user_quota(owner, delta)

        tags_raw = payload.get("tags", existing["tags"])
        tags = ",".join(dict.fromkeys(t.strip()[:24] for t in str(tags_raw or "").replace("，", ",").split(",") if t.strip()))
        pinned = int(bool(payload.get("pinned", existing["pinned"])))
        cur_locked = int(bool(existing["locked"])) if "locked" in existing.keys() else 0
        locked = int(bool(payload["locked"])) if "locked" in payload else cur_locked
        # Enforce cloud lock: if already locked and caller did not unlock, block content/title overwrite
        if cur_locked and locked:
            if ("content" in payload and content != existing["content"]) or ("title" in payload and title != existing["title"]):
                raise ValueError("文档处于云端锁定状态，请先解锁后再编辑内容")
        nb_id = existing["notebook_id"]
        parent_id = existing["parent_id"]
        if "notebook_id" in payload and payload["notebook_id"] not in (None, ""):
            nb_id = int(payload["notebook_id"])
            if not db.execute("SELECT 1 FROM notebooks WHERE id = ? AND owner = ?", (nb_id, owner)).fetchone():
                raise ValueError("目标笔记本不存在")
        if "parent_id" in payload:
            raw_pid = payload["parent_id"]
            if raw_pid in (None, "", 0):
                parent_id = None
            else:
                pid = int(raw_pid)
                if pid == int(note_id):
                    raise ValueError("不能将文档设为自身的子文档")
                # Prevent circular parent chain
                walk = pid
                for _ in range(30):
                    if walk is None:
                        break
                    if walk == int(note_id):
                        raise ValueError("不能移动到自身子文档下")
                    prow = db.execute("SELECT parent_id FROM notes WHERE id = ? AND owner = ?", (walk, owner)).fetchone()
                    walk = prow["parent_id"] if prow else None
                parent_id = pid

        ts = _now()
        with db:
            # Save revision snapshot if content changed meaningfully and >= 120s since last snapshot
            if content != existing["content"] and existing["content"]:
                last_rev = db.execute(
                    "SELECT created_at FROM note_revisions WHERE note_id = ? ORDER BY id DESC LIMIT 1",
                    (int(note_id),),
                ).fetchone()
                if not last_rev or (ts - float(last_rev["created_at"])) >= 120.0 or payload.get("snapshot"):
                    db.execute(
                        "INSERT INTO note_revisions(note_id, owner, title, doc_type, language, content, created_at) VALUES (?, ?, ?, ?, ?, ?, ?)",
                        (int(note_id), owner, existing["title"], existing["doc_type"], existing["language"], existing["content"], ts),
                    )
                    db.execute(
                        "DELETE FROM note_revisions WHERE note_id = ? AND id NOT IN "
                        "(SELECT id FROM note_revisions WHERE note_id = ? ORDER BY id DESC LIMIT 15)",
                        (int(note_id), int(note_id)),
                    )
            db.execute(
                "UPDATE notes SET notebook_id = ?, parent_id = ?, title = ?, doc_type = ?, language = ?, "
                "content = ?, tags = ?, pinned = ?, locked = ?, updated_at = ? WHERE id = ? AND owner = ?",
                (nb_id, parent_id, title, doc_type, language, content, tags, pinned, locked, ts, int(note_id), owner),
            )
            row = dict(db.execute("SELECT * FROM notes WHERE id = ?", (int(note_id),)).fetchone())
    return {"ok": True, "note": row}


def list_note_revisions(owner: str, note_id: int) -> dict:
    acc = resolve_user_access(owner)
    if not acc["allowed"]:
        raise PermissionError(acc["reason"])
    with notes_db() as db:
        rows = [dict(r) for r in db.execute(
            "SELECT id, note_id, title, doc_type, language, LENGTH(content) AS content_len, SUBSTR(content, 1, 140) AS preview, created_at "
            "FROM note_revisions WHERE note_id = ? AND owner = ? ORDER BY id DESC LIMIT 15",
            (int(note_id), owner),
        ).fetchall()]
    return {"ok": True, "revisions": rows}


def restore_note_revision(owner: str, note_id: int, rev_id: int) -> dict:
    acc = resolve_user_access(owner)
    if not acc["allowed"]:
        raise PermissionError(acc["reason"])
    with notes_db() as db:
        rev = db.execute(
            "SELECT * FROM note_revisions WHERE id = ? AND note_id = ? AND owner = ?",
            (int(rev_id), int(note_id), owner),
        ).fetchone()
        if not rev:
            raise ValueError("历史版本不存在")
    return update_note(owner, note_id, {
        "title": rev["title"],
        "doc_type": rev["doc_type"],
        "language": rev["language"],
        "content": rev["content"],
        "snapshot": True,
    })


def mutate_notes_trash_or_delete(owner: str, ids: list, action: str = "trash") -> dict:
    """action: trash | restore | permanent"""
    acc = resolve_user_access(owner)
    if not acc["allowed"]:
        raise PermissionError(acc["reason"])
    if not isinstance(ids, list) or not 1 <= len(ids) <= 500:
        raise ValueError("请选择 1 到 500 篇文档")
    clean_ids = list(dict.fromkeys(int(x) for x in ids))
    if action not in {"trash", "restore", "permanent"}:
        raise ValueError("操作类型无效")

    ts = _now()
    files_to_remove = []
    with _DB_LOCK, notes_db() as db:
        # Include child documents when trashing or permanently deleting
        expanded = set(clean_ids)
        if action in {"trash", "permanent"}:
            frontier = list(clean_ids)
            for _ in range(20):
                if not frontier:
                    break
                ph = ",".join("?" for _ in frontier)
                kids = [r[0] for r in db.execute(
                    f"SELECT id FROM notes WHERE owner = ? AND parent_id IN ({ph})",
                    [owner, *frontier],
                ).fetchall()]
                new_kids = [k for k in kids if k not in expanded]
                expanded.update(new_kids)
                frontier = new_kids
        id_list = sorted(expanded)
        ph = ",".join("?" for _ in id_list)
        with db:
            if action == "trash":
                cur = db.execute(
                    f"UPDATE notes SET trashed = 1, trashed_at = ?, updated_at = ? WHERE owner = ? AND id IN ({ph})",
                    [ts, ts, owner, *id_list],
                )
                affected = cur.rowcount
            elif action == "restore":
                cur = db.execute(
                    f"UPDATE notes SET trashed = 0, trashed_at = NULL, updated_at = ? WHERE owner = ? AND id IN ({ph})",
                    [ts, owner, *id_list],
                )
                affected = cur.rowcount
            else:
                files_to_remove = db.execute(
                    f"SELECT id, storage_key, storage_backend FROM note_files WHERE owner = ? AND note_id IN ({ph})",
                    [owner, *id_list],
                ).fetchall()
                db.execute(f"DELETE FROM note_files WHERE owner = ? AND note_id IN ({ph})", [owner, *id_list])
                cur = db.execute(f"DELETE FROM notes WHERE owner = ? AND id IN ({ph})", [owner, *id_list])
                affected = cur.rowcount

    for f in files_to_remove:
        try:
            ns.storage_delete(f["storage_key"], f["storage_backend"])
        except Exception:
            pass
    return {"ok": True, "action": action, "affected": affected, "ids": id_list}


def empty_user_trash(owner: str) -> dict:
    acc = resolve_user_access(owner)
    if not acc["allowed"]:
        raise PermissionError(acc["reason"])
    with notes_db() as db:
        ids = [r[0] for r in db.execute("SELECT id FROM notes WHERE owner = ? AND trashed = 1", (owner,)).fetchall()]
    if not ids:
        return {"ok": True, "affected": 0}
    return mutate_notes_trash_or_delete(owner, ids, action="permanent")


# ---------------------------------------------------------------------------
# File Vault (Upload / Preview / Download / Single & Batch Delete)
# ---------------------------------------------------------------------------
def _safe_filename(name: str) -> str:
    base = Path(str(name or "file")).name
    base = re.sub(r"[\x00-\x1f/\\<>:\"|?*]", "_", base).strip()
    if not base or base in {".", ".."}:
        base = f"file_{int(time.time())}"
    return base[:180]


def upload_user_file(owner: str, filename: str, raw_bytes: bytes, content_type: str = "", note_id=None) -> dict:
    acc = resolve_user_access(owner)
    if not acc["allowed"]:
        raise PermissionError(acc["reason"])
    if not raw_bytes:
        raise ValueError("上传文件内容不能为空")
    _check_user_quota(owner, len(raw_bytes))

    fname = _safe_filename(filename)
    ctype = str(content_type or "").split(";", 1)[0].strip().lower()
    if not ctype or "/" not in ctype:
        ctype = mimetypes.guess_type(fname)[0] or "application/octet-stream"
    sha = hashlib.sha256(raw_bytes).hexdigest()
    ext = Path(fname).suffix.lower()[:16]
    if not re.fullmatch(r"\.[a-z0-9]{1,12}", ext or ""):
        ext = ""
    owner_dir = re.sub(r"[^a-z0-9._@-]", "_", owner.lower())
    ym = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m")
    storage_key = f"{owner_dir}/{ym}/{int(time.time() * 1000)}_{secrets.token_hex(6)}{ext}"

    if note_id not in (None, "", 0):
        note_id = int(note_id)
        with notes_db() as db:
            if not db.execute("SELECT 1 FROM notes WHERE id = ? AND owner = ?", (note_id, owner)).fetchone():
                raise ValueError("关联文档不存在")
    else:
        note_id = None

    backend_used = ns.storage_put(storage_key, raw_bytes, content_type=ctype)
    ts = _now()
    with _DB_LOCK, notes_db() as db:
        with db:
            cur = db.execute(
                "INSERT INTO note_files(owner, note_id, filename, content_type, size, sha256, storage_backend, storage_key, created_at) "
                "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                (owner, note_id, fname, ctype, len(raw_bytes), sha, backend_used, storage_key, ts),
            )
            row = dict(db.execute(
                "SELECT id, note_id, filename, content_type, size, sha256, storage_backend, created_at FROM note_files WHERE id = ?",
                (cur.lastrowid,),
            ).fetchone())
    return {"ok": True, "file": row, "access": resolve_user_access(owner)}


def list_user_files(owner: str, q: str = "", note_id=None) -> dict:
    acc = resolve_user_access(owner)
    if not acc["allowed"]:
        raise PermissionError(acc["reason"])
    clauses = ["owner = ?"]
    params = [owner]
    if note_id not in (None, "", "all"):
        clauses.append("note_id = ?")
        params.append(int(note_id))
    q = str(q or "").strip().lower()
    if q:
        clauses.append("INSTR(LOWER(filename), ?) > 0")
        params.append(q)
    with notes_db() as db:
        rows = [dict(r) for r in db.execute(
            f"SELECT id, note_id, filename, content_type, size, sha256, storage_backend, created_at "
            f"FROM note_files WHERE {' AND '.join(clauses)} ORDER BY created_at DESC LIMIT 500",
            params,
        ).fetchall()]
    return {"ok": True, "files": rows, "access": acc}


def read_user_file(owner: str, file_id: int) -> tuple:
    acc = resolve_user_access(owner)
    if not acc["allowed"]:
        raise PermissionError(acc["reason"])
    with notes_db() as db:
        row = db.execute("SELECT * FROM note_files WHERE id = ? AND owner = ?", (int(file_id), owner)).fetchone()
        if not row:
            raise ValueError("文件不存在或无权访问")
    data = ns.storage_get(row["storage_key"], row["storage_backend"])
    return dict(row), data


def delete_user_files(owner: str, ids: list) -> dict:
    acc = resolve_user_access(owner)
    if not acc["allowed"]:
        raise PermissionError(acc["reason"])
    if not isinstance(ids, list) or not 1 <= len(ids) <= 200:
        raise ValueError("每次请选择 1 到 200 个文件")
    clean_ids = list(dict.fromkeys(int(x) for x in ids))
    ph = ",".join("?" for _ in clean_ids)
    with _DB_LOCK, notes_db() as db:
        rows = db.execute(
            f"SELECT id, storage_key, storage_backend, size FROM note_files WHERE owner = ? AND id IN ({ph})",
            [owner, *clean_ids],
        ).fetchall()
        with db:
            db.execute(f"DELETE FROM note_files WHERE owner = ? AND id IN ({ph})", [owner, *clean_ids])
    freed = 0
    for r in rows:
        freed += int(r["size"] or 0)
        try:
            ns.storage_delete(r["storage_key"], r["storage_backend"])
        except Exception:
            pass
    return {"ok": True, "deleted": len(rows), "freed_bytes": freed, "access": resolve_user_access(owner)}


# ---------------------------------------------------------------------------
# Portable Cross-Server Export & Import (ZIP: JSON + Clean Markdown Tree + Files)
# ---------------------------------------------------------------------------
def build_portable_zip(dest_path: Path, owner: str = "", include_files: bool = True) -> dict:
    """Create a portable archive containing manifest.json, clean Markdown/Code/HTML tree,
    and all file blobs (works across servers and for Google Drive backups)."""
    scfg = ns.load_storage_config(mask_secrets=False)
    where_owner = " WHERE owner = ?" if owner else ""
    params = [owner] if owner else []
    with notes_db() as db:
        notebooks = [dict(r) for r in db.execute(f"SELECT * FROM notebooks{where_owner} ORDER BY id", params).fetchall()]
        notes = [dict(r) for r in db.execute(f"SELECT * FROM notes{where_owner} ORDER BY id", params).fetchall()]
        files = [dict(r) for r in db.execute(f"SELECT * FROM note_files{where_owner} ORDER BY id", params).fetchall()]
        domain_policies = [] if owner else [dict(r) for r in db.execute("SELECT * FROM notes_domain_policies").fetchall()]
        user_policies = [] if owner else [dict(r) for r in db.execute("SELECT * FROM notes_user_policies").fetchall()]
        global_pol = {} if owner else get_global_policy()

    nb_map = {n["id"]: n["name"] for n in notebooks}
    exported_files = 0
    skipped_files = 0

    with zipfile.ZipFile(dest_path, "w", compression=zipfile.ZIP_DEFLATED, compresslevel=6) as zf:
        manifest = {
            "format": "mailu-notes-portable-v1",
            "exported_at": datetime.datetime.now(datetime.timezone.utc).isoformat(),
            "scope_owner": owner or "ALL",
            "global_policy": global_pol,
            "domain_policies": domain_policies,
            "user_policies": user_policies,
            "notebooks": notebooks,
            "notes": notes,
            "files": files,
        }
        zf.writestr("manifest.json", json.dumps(manifest, ensure_ascii=False, indent=2))

        # Human-readable Markdown / Code / HTML folder tree for universal portability
        ext_map = {"markdown": ".md", "html": ".html", "code": ".txt"}
        code_ext = {"python": ".py", "javascript": ".js", "typescript": ".ts", "css": ".css", "bash": ".sh", "sql": ".sql", "json": ".json", "yaml": ".yml", "go": ".go", "nginx": ".conf"}
        for n in notes:
            if n.get("trashed"):
                continue
            ext = code_ext.get(n.get("language", ""), ".txt") if n.get("doc_type") == "code" else ext_map.get(n.get("doc_type"), ".md")
            nb_name = _safe_filename(nb_map.get(n.get("notebook_id"), "默认笔记本"))
            safe_title = _safe_filename(n.get("title") or f"note_{n['id']}")
            zf.writestr(f"readable/{n['owner']}/{nb_name}/{n['id']}_{safe_title}{ext}", str(n.get("content") or ""))

        if include_files:
            for f in files:
                try:
                    blob = ns.storage_get(f["storage_key"], f["storage_backend"], cfg=scfg)
                    zf.writestr(f"files/{f['id']}_{_safe_filename(f['filename'])}", blob)
                    exported_files += 1
                except Exception:
                    skipped_files += 1

    return {
        "notebooks": len(notebooks),
        "notes": len(notes),
        "files_exported": exported_files,
        "files_skipped": skipped_files,
        "size": dest_path.stat().st_size,
    }


def import_portable_zip(zip_path: Path, force_owner: str = "") -> dict:
    """Import a Mailu Notes portable ZIP (either per-user or full cross-server restore)."""
    scfg = ns.load_storage_config(mask_secrets=False)
    active_backend = scfg.get("backend", "local")
    with zipfile.ZipFile(zip_path, "r") as zf:
        if "manifest.json" not in zf.namelist():
            raise ValueError("无效的迁移包：缺少 manifest.json")
        manifest = json.loads(zf.read("manifest.json").decode("utf-8"))
        if manifest.get("format") != "mailu-notes-portable-v1":
            raise ValueError("不支持的备份包格式")

        nb_id_map = {}
        note_id_map = {}
        imported_nbs = 0
        imported_notes = 0
        imported_files = 0

        with _DB_LOCK, notes_db() as db:
            with db:
                # Restore policies only in admin full-restore mode
                if not force_owner:
                    if isinstance(manifest.get("global_policy"), dict) and manifest["global_policy"]:
                        gp = manifest["global_policy"]
                        db.execute("INSERT OR REPLACE INTO notes_settings(key, value) VALUES ('default_enabled', ?)", ("1" if gp.get("default_enabled") else "0",))
                        db.execute("INSERT OR REPLACE INTO notes_settings(key, value) VALUES ('default_quota_mb', ?)", (str(int(gp.get("default_quota_mb", 50))),))
                        db.execute("INSERT OR REPLACE INTO notes_settings(key, value) VALUES ('default_max_file_mb', ?)", (str(int(gp.get("default_max_file_mb", 10))),))
                    for dp in manifest.get("domain_policies") or []:
                        db.execute(
                            "INSERT OR REPLACE INTO notes_domain_policies(domain, enabled, quota_mb, max_file_mb, updated_at) VALUES (?, ?, ?, ?, ?)",
                            (dp["domain"], int(bool(dp["enabled"])), int(dp["quota_mb"]), int(dp["max_file_mb"]), float(dp.get("updated_at") or _now())),
                        )
                    for up in manifest.get("user_policies") or []:
                        db.execute(
                            "INSERT OR REPLACE INTO notes_user_policies(mailbox, enabled, quota_mb, max_file_mb, note, updated_at) VALUES (?, ?, ?, ?, ?, ?)",
                            (up["mailbox"], up.get("enabled"), up.get("quota_mb"), up.get("max_file_mb"), str(up.get("note") or ""), float(up.get("updated_at") or _now())),
                        )

                for nb in manifest.get("notebooks") or []:
                    owner = force_owner or str(nb.get("owner") or "").lower()
                    if not owner:
                        continue
                    existing = db.execute("SELECT id FROM notebooks WHERE owner = ? AND name = ? LIMIT 1", (owner, nb["name"])).fetchone()
                    if existing:
                        nb_id_map[nb["id"]] = int(existing["id"])
                    else:
                        cur = db.execute(
                            "INSERT INTO notebooks(owner, name, icon, color, sort_order, created_at, updated_at) VALUES (?, ?, ?, ?, ?, ?, ?)",
                            (owner, str(nb["name"])[:80], str(nb.get("icon") or "book")[:32], str(nb.get("color") or "#3c68cb")[:16],
                             int(nb.get("sort_order") or 0), float(nb.get("created_at") or _now()), float(nb.get("updated_at") or _now())),
                        )
                        nb_id_map[nb["id"]] = int(cur.lastrowid)
                        imported_nbs += 1

                # First pass: insert notes without parent_id
                pending_parents = []
                for n in manifest.get("notes") or []:
                    owner = force_owner or str(n.get("owner") or "").lower()
                    if not owner:
                        continue
                    new_nb = nb_id_map.get(n.get("notebook_id")) or _ensure_default_notebook(owner, db)
                    cur = db.execute(
                        "INSERT INTO notes(owner, notebook_id, parent_id, title, doc_type, language, content, tags, pinned, locked, trashed, trashed_at, sort_order, created_at, updated_at) "
                        "VALUES (?, ?, NULL, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)",
                        (
                            owner, new_nb, str(n.get("title") or "未命名文档")[:200],
                            n.get("doc_type") if n.get("doc_type") in {"markdown", "code", "html"} else "markdown",
                            str(n.get("language") or "plaintext")[:32], str(n.get("content") or ""),
                            str(n.get("tags") or ""), int(bool(n.get("pinned"))), int(bool(n.get("locked"))), int(bool(n.get("trashed"))),
                            n.get("trashed_at"), int(n.get("sort_order") or 0),
                            float(n.get("created_at") or _now()), float(n.get("updated_at") or _now()),
                        ),
                    )
                    new_id = int(cur.lastrowid)
                    note_id_map[n["id"]] = new_id
                    if n.get("parent_id"):
                        pending_parents.append((new_id, n["parent_id"]))
                    imported_notes += 1

                for new_id, old_pid in pending_parents:
                    mapped_pid = note_id_map.get(old_pid)
                    if mapped_pid and mapped_pid != new_id:
                        db.execute("UPDATE notes SET parent_id = ? WHERE id = ?", (mapped_pid, new_id))

        # Restore file blobs into current active storage backend
        file_entries = {name: name for name in zf.namelist() if name.startswith("files/")}
        for f in manifest.get("files") or []:
            owner = force_owner or str(f.get("owner") or "").lower()
            if not owner:
                continue
            arc_name = f"files/{f['id']}_{_safe_filename(f['filename'])}"
            if arc_name not in file_entries:
                continue
            raw = zf.read(arc_name)
            if force_owner:
                _check_user_quota(owner, len(raw))
            sha = hashlib.sha256(raw).hexdigest()
            ext = Path(_safe_filename(f["filename"])).suffix.lower()[:12]
            if not re.fullmatch(r"\.[a-z0-9]{1,12}", ext or ""):
                ext = ""
            owner_dir = re.sub(r"[^a-z0-9._@-]", "_", owner)
            ym = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m")
            new_key = f"{owner_dir}/{ym}/{int(time.time() * 1000)}_{secrets.token_hex(6)}{ext}"
            used_backend = ns.storage_put(new_key, raw, content_type=f.get("content_type") or "application/octet-stream", backend=active_backend, cfg=scfg)
            with _DB_LOCK, notes_db() as db:
                with db:
                    db.execute(
                        "INSERT INTO note_files(owner, note_id, filename, content_type, size, sha256, storage_backend, storage_key, created_at) "
                        "VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?)",
                        (owner, note_id_map.get(f.get("note_id")), _safe_filename(f["filename"]),
                         f.get("content_type") or "application/octet-stream", len(raw), sha, used_backend, new_key, float(f.get("created_at") or _now())),
                    )
            imported_files += 1

    return {
        "ok": True,
        "notebooks": imported_nbs,
        "notes": imported_notes,
        "files": imported_files,
        "backend": active_backend,
    }


# ---------------------------------------------------------------------------
# Admin Console APIs: Policies, Usage Overview, Cascade Purge, Google Drive Backup
# ---------------------------------------------------------------------------
def admin_overview() -> dict:
    domains, users = _mailu_domains_and_users()
    gpol = get_global_policy()
    scfg = ns.load_storage_config(mask_secrets=True)
    disk_info = {}
    try:
        disk_info = ns.check_local_disk_safety(0)
    except ValueError as exc:
        disk_info = {"warning": str(exc)}

    with notes_db() as db:
        dpol_rows = {r["domain"]: dict(r) for r in db.execute("SELECT * FROM notes_domain_policies").fetchall()}
        upol_rows = {r["mailbox"]: dict(r) for r in db.execute("SELECT * FROM notes_user_policies").fetchall()}
        note_stats = {
            r["owner"]: (int(r[1]), int(r[2] or 0))
            for r in db.execute("SELECT owner, COUNT(*), COALESCE(SUM(LENGTH(content)), 0) FROM notes GROUP BY owner").fetchall()
        }
        file_stats = {
            r["owner"]: (int(r[1]), int(r[2] or 0))
            for r in db.execute("SELECT owner, COUNT(*), COALESCE(SUM(size), 0) FROM note_files GROUP BY owner").fetchall()
        }
        backend_dist = {
            r[0]: {"count": int(r[1]), "bytes": int(r[2] or 0)}
            for r in db.execute("SELECT storage_backend, COUNT(*), COALESCE(SUM(size), 0) FROM note_files GROUP BY storage_backend").fetchall()
        }

    domain_list = []
    for d in domains:
        dp = dpol_rows.get(d)
        d_users = [u for u in users if u["domain"] == d]
        domain_list.append({
            "domain": d,
            "users_count": len(d_users),
            "enabled": bool(dp["enabled"]) if dp else gpol["default_enabled"],
            "has_policy": dp is not None,
            "quota_mb": int(dp["quota_mb"]) if dp else gpol["default_quota_mb"],
            "max_file_mb": int(dp["max_file_mb"]) if dp else gpol["default_max_file_mb"],
        })

    user_list = []
    enabled_users_count = 0
    total_notes = 0
    total_files = 0
    total_bytes = 0
    for u in users:
        box = u["email"]
        dom = u["domain"]
        dp = dpol_rows.get(dom)
        up = upol_rows.get(box)
        eff_enabled = gpol["default_enabled"]
        eff_quota = gpol["default_quota_mb"]
        eff_max_file = gpol["default_max_file_mb"]
        source = "global"
        if dp:
            eff_enabled = bool(dp["enabled"])
            eff_quota = int(dp["quota_mb"])
            eff_max_file = int(dp["max_file_mb"])
            source = "domain"
        if up:
            if up["enabled"] is not None:
                eff_enabled = bool(up["enabled"])
                source = "user"
            if up["quota_mb"] is not None:
                eff_quota = int(up["quota_mb"])
            if up["max_file_mb"] is not None:
                eff_max_file = int(up["max_file_mb"])
        if eff_enabled and u["enabled"]:
            enabled_users_count += 1
        nc, nb = note_stats.get(box, (0, 0))
        fc, fb = file_stats.get(box, (0, 0))
        total_notes += nc
        total_files += fc
        total_bytes += nb + fb
        user_list.append({
            "email": box,
            "domain": dom,
            "account_enabled": u["enabled"],
            "global_admin": u["global_admin"],
            "effective_enabled": eff_enabled and u["enabled"],
            "override_enabled": None if (not up or up["enabled"] is None) else bool(up["enabled"]),
            "policy_source": source,
            "quota_mb": eff_quota,
            "override_quota_mb": up["quota_mb"] if up else None,
            "max_file_mb": eff_max_file,
            "override_max_file_mb": up["max_file_mb"] if up else None,
            "notes_count": nc,
            "files_count": fc,
            "used_bytes": nb + fb,
        })

    return {
        "ok": True,
        "summary": {
            "total_domains": len(domains),
            "total_users": len(users),
            "enabled_users": enabled_users_count,
            "total_notes": total_notes,
            "total_files": total_files,
            "total_bytes": total_bytes,
            "max_total_mb": scfg.get("max_total_mb", 1024),
            "active_backend": scfg.get("backend", "local"),
            "backend_distribution": backend_dist,
            "disk": disk_info,
        },
        "global_policy": gpol,
        "domains": domain_list,
        "users": user_list,
        "storage_config": scfg,
        "migration": ns.migration_status(),
    }


def admin_save_domain_policy(payload: dict) -> dict:
    dom = str(payload.get("domain") or "").strip().lower()
    if not DOMAIN_RE.fullmatch(dom):
        raise ValueError("域名格式无效")
    domains, _ = _mailu_domains_and_users()
    if dom not in domains:
        raise ValueError(f"域名不在本站托管列表：{dom}")
    enabled = 1 if payload.get("enabled") else 0
    quota_mb = int(payload.get("quota_mb", 50) or 50)
    max_file_mb = int(payload.get("max_file_mb", 10) or 10)
    if not 5 <= quota_mb <= 102400:
        raise ValueError("单邮箱配额必须在 5 MB – 100 GB 之间")
    if not 1 <= max_file_mb <= 200:
        raise ValueError("单文件上限必须在 1 – 200 MB 之间")
    with _DB_LOCK, notes_db() as db:
        with db:
            db.execute(
                "INSERT INTO notes_domain_policies(domain, enabled, quota_mb, max_file_mb, updated_at) VALUES (?, ?, ?, ?, ?) "
                "ON CONFLICT(domain) DO UPDATE SET enabled=excluded.enabled, quota_mb=excluded.quota_mb, max_file_mb=excluded.max_file_mb, updated_at=excluded.updated_at",
                (dom, enabled, quota_mb, max_file_mb, _now()),
            )
    return {"ok": True, "domain": dom, "enabled": bool(enabled), "quota_mb": quota_mb, "max_file_mb": max_file_mb}


def admin_save_user_policy(payload: dict) -> dict:
    raw_boxes = payload.get("mailboxes") or ([payload.get("mailbox")] if payload.get("mailbox") else [])
    if isinstance(raw_boxes, str):
        raw_boxes = [raw_boxes]
    if not isinstance(raw_boxes, list) or not raw_boxes:
        raise ValueError("请指定至少一个邮箱地址")
    mode = payload.get("mode")  # "allow" | "deny" | "inherit"
    if mode == "allow":
        enabled_val = 1
    elif mode == "deny":
        enabled_val = 0
    elif mode == "inherit":
        enabled_val = None
    else:
        ev = payload.get("enabled")
        enabled_val = None if ev is None else (1 if ev else 0)

    quota_mb = payload.get("quota_mb")
    quota_val = None if quota_mb in (None, "") else int(quota_mb)
    if quota_val is not None and not 5 <= quota_val <= 102400:
        raise ValueError("单邮箱配额必须在 5 MB – 100 GB 之间")
    max_file_mb = payload.get("max_file_mb")
    max_file_val = None if max_file_mb in (None, "") else int(max_file_mb)
    if max_file_val is not None and not 1 <= max_file_val <= 200:
        raise ValueError("单文件上限必须在 1 – 200 MB 之间")

    _, users = _mailu_domains_and_users()
    valid_boxes = {u["email"] for u in users}
    updated = []
    ts = _now()
    with _DB_LOCK, notes_db() as db:
        with db:
            for raw in raw_boxes[:200]:
                box = str(raw or "").strip().lower()
                if box not in valid_boxes:
                    raise ValueError(f"邮箱不存在：{box}")
                if enabled_val is None and quota_val is None and max_file_val is None:
                    db.execute("DELETE FROM notes_user_policies WHERE mailbox = ?", (box,))
                else:
                    db.execute(
                        "INSERT INTO notes_user_policies(mailbox, enabled, quota_mb, max_file_mb, note, updated_at) VALUES (?, ?, ?, ?, '', ?) "
                        "ON CONFLICT(mailbox) DO UPDATE SET enabled=excluded.enabled, quota_mb=excluded.quota_mb, max_file_mb=excluded.max_file_mb, updated_at=excluded.updated_at",
                        (box, enabled_val, quota_val, max_file_val, ts),
                    )
                updated.append(box)
    return {"ok": True, "updated": updated}


def purge_mailbox_notes(mailboxes_list: list) -> dict:
    """Cascade cleanup for one or more mailboxes (called by admin UI or Mailu batch-delete)."""
    boxes = [str(x or "").strip().lower() for x in (mailboxes_list or []) if str(x or "").strip()]
    if not boxes:
        return {"ok": True, "deleted_notes": 0, "deleted_files": 0, "freed_bytes": 0}
    ph = ",".join("?" for _ in boxes)
    with _DB_LOCK, notes_db() as db:
        files = db.execute(f"SELECT storage_key, storage_backend, size FROM note_files WHERE owner IN ({ph})", boxes).fetchall()
        with db:
            del_notes = db.execute(f"DELETE FROM notes WHERE owner IN ({ph})", boxes).rowcount
            db.execute(f"DELETE FROM notebooks WHERE owner IN ({ph})", boxes)
            db.execute(f"DELETE FROM note_files WHERE owner IN ({ph})", boxes)
            db.execute(f"DELETE FROM notes_user_policies WHERE mailbox IN ({ph})", boxes)
    freed = 0
    for f in files:
        freed += int(f["size"] or 0)
        try:
            ns.storage_delete(f["storage_key"], f["storage_backend"])
        except Exception:
            pass
    return {"ok": True, "deleted_notes": del_notes, "deleted_files": len(files), "freed_bytes": freed}


def admin_trigger_migration(payload: dict) -> dict:
    target = str(payload.get("target_backend") or "").strip().lower()
    delete_source = bool(payload.get("delete_source", False))
    with notes_db() as db:
        rows = [dict(r) for r in db.execute("SELECT id, storage_key, storage_backend, content_type, sha256 FROM note_files ORDER BY id").fetchall()]

    def _update_row(fid: int, new_backend: str):
        with _DB_LOCK, notes_db() as db:
            with db:
                db.execute("UPDATE note_files SET storage_backend = ? WHERE id = ?", (new_backend, int(fid)))

    return ns.start_storage_migration(rows, target, _update_row, delete_source=delete_source)


def admin_gdrive_test(payload: dict = None) -> dict:
    cur = ns.load_storage_config(mask_secrets=False)["gdrive"]
    merged = dict(cur)
    if isinstance(payload, dict):
        for k in ("client_id", "client_secret", "refresh_token", "folder_id", "folder_name"):
            if k in payload and payload[k] != "********":
                merged[k] = payload[k]
    t0 = time.monotonic()
    cli = ns.GoogleDriveClient(merged)
    about = cli.about()
    fid = cli.ensure_folder()
    quota = about.get("storageQuota") or {}
    user = about.get("user") or {}
    return {
        "ok": True,
        "latency_ms": round((time.monotonic() - t0) * 1000, 1),
        "email": user.get("emailAddress", ""),
        "display_name": user.get("displayName", ""),
        "folder_id": fid,
        "quota_limit": int(quota.get("limit") or 0),
        "quota_usage": int(quota.get("usage") or 0),
    }


def admin_gdrive_backup_now(include_files: bool = None) -> dict:
    if not _BACKUP_LOCK.acquire(blocking=False):
        raise ValueError("当前已有 Google Drive 备份任务正在运行，请稍候")
    t0 = time.monotonic()
    tmp_path = None
    try:
        scfg = ns.load_storage_config(mask_secrets=False)
        gd = scfg["gdrive"]
        inc = bool(gd.get("include_files", True)) if include_files is None else bool(include_files)
        cli = ns.GoogleDriveClient(gd)
        folder_id = cli.ensure_folder()
        fd, tmp_name = tempfile.mkstemp(prefix="mailu-notes-gdrive-", suffix=".zip")
        os.close(fd)
        tmp_path = Path(tmp_name)
        stats = build_portable_zip(tmp_path, owner="", include_files=inc)
        stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%d-%H%M%S")
        fname = f"mailu-notes-backup-{stamp}.zip"
        uploaded = cli.upload_resumable(tmp_path, fname, mime_type="application/zip")
        cli.prune_old(int(gd.get("keep_count", 10)))
        ns.update_gdrive_status(
            "ok", error="", file_name=uploaded.get("name", fname),
            file_id=uploaded.get("id", ""), folder_id=folder_id,
        )
        return {
            "ok": True,
            "file": uploaded,
            "stats": stats,
            "folder_id": folder_id,
            "elapsed_ms": round((time.monotonic() - t0) * 1000, 1),
        }
    except Exception as exc:
        ns.update_gdrive_status("error", error=str(exc))
        raise
    finally:
        if tmp_path and tmp_path.exists():
            try:
                tmp_path.unlink()
            except OSError:
                pass
        _BACKUP_LOCK.release()


def admin_gdrive_list_backups() -> dict:
    gd = ns.load_storage_config(mask_secrets=False)["gdrive"]
    if not gd.get("refresh_token"):
        return {"ok": True, "configured": False, "backups": []}
    cli = ns.GoogleDriveClient(gd)
    return {"ok": True, "configured": True, "folder_id": cli.ensure_folder(), "backups": cli.list_backups(limit=30)}


def admin_gdrive_restore(file_id: str) -> dict:
    gd = ns.load_storage_config(mask_secrets=False)["gdrive"]
    cli = ns.GoogleDriveClient(gd)
    fd, tmp_name = tempfile.mkstemp(prefix="mailu-notes-restore-", suffix=".zip")
    os.close(fd)
    tmp_path = Path(tmp_name)
    try:
        cli.download_to(file_id, tmp_path)
        return import_portable_zip(tmp_path, force_owner="")
    finally:
        try:
            tmp_path.unlink(missing_ok=True)
        except OSError:
            pass


def admin_gdrive_delete_backups(file_ids: list) -> dict:
    if isinstance(file_ids, str):
        file_ids = [file_ids]
    if not isinstance(file_ids, list) or not 1 <= len(file_ids) <= 50:
        raise ValueError("请选择 1 到 50 个云端备份文件")
    gd = ns.load_storage_config(mask_secrets=False)["gdrive"]
    cli = ns.GoogleDriveClient(gd)
    deleted = 0
    for fid in file_ids:
        cli.delete_file(str(fid))
        deleted += 1
    return {"ok": True, "deleted": deleted}


def _get_remote_client(target: str = ""):
    scfg = ns.load_storage_config(mask_secrets=False)
    t = str(target or "").strip().lower()
    if not t:
        t = scfg.get("remote_backup", {}).get("target") or (scfg.get("backend") if scfg.get("backend") in {"s3", "webdav"} else "s3")
    if t == "s3":
        return "s3", ns.S3Client(scfg["s3"]), scfg
    if t == "webdav":
        return "webdav", ns.WebDAVClient(scfg["webdav"]), scfg
    raise ValueError("远端快照目标仅支持 s3 或 webdav")


def admin_remote_backup_now(target: str = "", include_files: bool = None) -> dict:
    if not _BACKUP_LOCK.acquire(blocking=False):
        raise ValueError("当前已有备份任务正在运行，请稍候")
    t0 = time.monotonic()
    tmp_path = None
    t_used = target or ""
    try:
        t_used, cli, scfg = _get_remote_client(target)
        rb = scfg.get("remote_backup") or {}
        inc = bool(rb.get("include_files", True)) if include_files is None else bool(include_files)
        fd, tmp_name = tempfile.mkstemp(prefix="mailu-notes-remote-", suffix=".zip")
        os.close(fd)
        tmp_path = Path(tmp_name)
        stats = build_portable_zip(tmp_path, owner="", include_files=inc)
        stamp = datetime.datetime.now(datetime.timezone.utc).strftime("%Y%m%d-%H%M%S")
        fname = f"mailu-notes-backup-{stamp}.zip"
        key = f"_backups/{fname}"
        cli.put_object(key, tmp_path.read_bytes(), content_type="application/zip")
        # Prune old snapshots beyond keep_count
        keep = max(1, int(rb.get("keep_count", 10) or 10))
        try:
            existing = [
                it for it in cli.list_objects("_backups")
                if str(it.get("name", "")).startswith("mailu-notes-backup-") and str(it.get("name", "")).endswith(".zip")
            ]
            for old in existing[keep:]:
                try:
                    cli.delete_object(old["key"])
                except Exception:
                    pass
        except Exception:
            pass
        ns.update_remote_backup_status(t_used, "ok", error="", key=key)
        return {
            "ok": True,
            "target": t_used,
            "key": key,
            "name": fname,
            "stats": stats,
            "elapsed_ms": round((time.monotonic() - t0) * 1000, 1),
        }
    except Exception as exc:
        ns.update_remote_backup_status(t_used, "error", error=str(exc))
        raise
    finally:
        if tmp_path and tmp_path.exists():
            try:
                tmp_path.unlink()
            except OSError:
                pass
        _BACKUP_LOCK.release()


def admin_remote_list_backups(target: str = "") -> dict:
    t_used, cli, _ = _get_remote_client(target)
    items = [
        it for it in cli.list_objects("_backups")
        if str(it.get("name", "")).endswith(".zip")
    ]
    return {"ok": True, "target": t_used, "backups": items}


def admin_remote_restore(target: str, key: str) -> dict:
    k = str(key or "").strip().lstrip("/")
    if not k or ".." in k or not k.endswith(".zip"):
        raise ValueError("远端备份路径无效")
    t_used, cli, _ = _get_remote_client(target)
    raw = cli.get_object(k)
    fd, tmp_name = tempfile.mkstemp(prefix="mailu-notes-rrestore-", suffix=".zip")
    os.close(fd)
    tmp_path = Path(tmp_name)
    try:
        tmp_path.write_bytes(raw)
        res = import_portable_zip(tmp_path, force_owner="")
        res["target"] = t_used
        res["key"] = k
        return res
    finally:
        try:
            tmp_path.unlink(missing_ok=True)
        except OSError:
            pass


def admin_remote_delete_backups(target: str, keys: list) -> dict:
    if isinstance(keys, str):
        keys = [keys]
    if not isinstance(keys, list) or not 1 <= len(keys) <= 50:
        raise ValueError("请选择 1 到 50 个远端备份文件")
    t_used, cli, _ = _get_remote_client(target)
    deleted = 0
    for k in keys:
        kk = str(k or "").strip().lstrip("/")
        if not kk or ".." in kk:
            continue
        cli.delete_object(kk)
        deleted += 1
    return {"ok": True, "target": t_used, "deleted": deleted}


def start_backup_scheduler():
    global _SCHEDULER_STARTED
    if _SCHEDULER_STARTED:
        return
    _SCHEDULER_STARTED = True
    intervals = {"6h": 21600, "daily": 86400, "weekly": 604800}

    def _loop():
        while not _STOP_EVENT.wait(300):
            try:
                scfg = ns.load_storage_config(mask_secrets=False)
                # 1. Google Drive scheduled backup
                gd = scfg.get("gdrive", {})
                if gd.get("enabled") and gd.get("refresh_token"):
                    sec = intervals.get(str(gd.get("schedule") or "off"))
                    if sec and (time.time() - float(gd.get("last_backup_at") or 0) >= sec):
                        logging.info("Running scheduled Google Drive backup for Mailu Notes...")
                        try:
                            admin_gdrive_backup_now()
                        except Exception:
                            logging.exception("Scheduled Google Drive backup failed")
                # 2. Remote S3 / WebDAV full snapshot scheduled backup
                rb = scfg.get("remote_backup", {})
                if rb.get("enabled") and rb.get("target") in {"s3", "webdav"}:
                    sec_r = intervals.get(str(rb.get("schedule") or "off"))
                    if sec_r and (time.time() - float(rb.get("last_backup_at") or 0) >= sec_r):
                        logging.info("Running scheduled remote (%s) snapshot backup for Mailu Notes...", rb.get("target"))
                        try:
                            admin_remote_backup_now(target=rb.get("target"))
                        except Exception:
                            logging.exception("Scheduled remote snapshot backup failed")
            except Exception:
                logging.exception("Backup scheduler loop error")

    threading.Thread(target=_loop, daemon=True, name="mail-notes-backup-scheduler").start()


def notes_storage_summary_for_panel() -> dict:
    """Lightweight summary exposed to Mailu's Storage & Attachments page."""
    try:
        with notes_db() as db:
            n_cnt, n_bytes = db.execute("SELECT COUNT(*), COALESCE(SUM(LENGTH(content)), 0) FROM notes").fetchone()
            f_cnt, f_bytes = db.execute("SELECT COUNT(*), COALESCE(SUM(size), 0) FROM note_files").fetchone()
        scfg = ns.load_storage_config(mask_secrets=False)
        return {
            "notes": int(n_cnt or 0),
            "files": int(f_cnt or 0),
            "bytes": int(n_bytes or 0) + int(f_bytes or 0),
            "backend": scfg.get("backend", "local"),
            "max_total_mb": scfg.get("max_total_mb", 1024),
        }
    except Exception:
        return {"notes": 0, "files": 0, "bytes": 0, "backend": "local", "max_total_mb": 1024}
