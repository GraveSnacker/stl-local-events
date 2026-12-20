"""SQLite persistence for events and digest subscribers."""

from __future__ import annotations

import json
import os
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Iterable

from stl_events.ics import event_uid
from stl_events.mapping import enrich_event

ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DB = ROOT / "data" / "stl_events.db"
SEED_PATH = ROOT / "data" / "events.json"
SEED_VERSION = "2026-12-20-297"


def utc_now() -> str:
    return datetime.now(timezone.utc).replace(microsecond=0).isoformat()


def _resolve_path(raw: str) -> Path:
    path = Path(raw)
    if not path.is_absolute():
        path = ROOT / path
    return path


def db_path() -> Path:
    """Return the SQLite file path.

    Render and local runs can point this at a persistent disk with DB_PATH
    (file) or DATA_DIR (directory). DATABASE_PATH remains supported for tests
    and older local setups.
    """
    raw = os.environ.get("DB_PATH")
    if raw:
        return _resolve_path(raw)
    data_dir = os.environ.get("DATA_DIR")
    if data_dir:
        return _resolve_path(data_dir) / "stl_events.db"
    raw = os.environ.get("DATABASE_PATH")
    if raw:
        return _resolve_path(raw)
    return DEFAULT_DB


def connect(path: Path | None = None) -> sqlite3.Connection:
    target = path or db_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(target)
    conn.row_factory = sqlite3.Row
    conn.execute("PRAGMA foreign_keys = ON")
    conn.execute("PRAGMA journal_mode = WAL")
    return conn


def init_db(conn: sqlite3.Connection) -> None:
    conn.executescript(
        """
        CREATE TABLE IF NOT EXISTS events (
            uid TEXT PRIMARY KEY,
            title TEXT NOT NULL,
            org TEXT NOT NULL,
            start TEXT NOT NULL,
            end TEXT,
            all_day INTEGER NOT NULL DEFAULT 0,
            location TEXT,
            description TEXT,
            source_url TEXT,
            scope TEXT NOT NULL,
            school_district TEXT,
            municipality TEXT,
            county TEXT NOT NULL
        );
        CREATE INDEX IF NOT EXISTS idx_events_start ON events(start);
        CREATE INDEX IF NOT EXISTS idx_events_scope ON events(scope);
        CREATE INDEX IF NOT EXISTS idx_events_district ON events(school_district);
        CREATE INDEX IF NOT EXISTS idx_events_county ON events(county);

        CREATE TABLE IF NOT EXISTS subscribers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            token TEXT NOT NULL UNIQUE,
            email TEXT NOT NULL UNIQUE,
            first_name TEXT,
            counties TEXT NOT NULL,
            school_districts TEXT NOT NULL,
            municipalities TEXT NOT NULL DEFAULT '[]',
            include_ssd INTEGER NOT NULL DEFAULT 0,
            include_metro INTEGER NOT NULL DEFAULT 1,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL,
            unsubscribed_at TEXT
        );
        CREATE INDEX IF NOT EXISTS idx_subscribers_token ON subscribers(token);

        CREATE TABLE IF NOT EXISTS app_meta (
            key TEXT PRIMARY KEY,
            value TEXT NOT NULL
        );
        """
    )
    _migrate(conn)
    conn.commit()


def _columns(conn: sqlite3.Connection, table: str) -> set[str]:
    return {row[1] for row in conn.execute(f"PRAGMA table_info({table})")}


def _migrate(conn: sqlite3.Connection) -> None:
    event_columns = _columns(conn, "events")
    if "municipality" not in event_columns:
        conn.execute("ALTER TABLE events ADD COLUMN municipality TEXT")
    subscriber_columns = _columns(conn, "subscribers")
    if "municipalities" not in subscriber_columns:
        conn.execute("ALTER TABLE subscribers ADD COLUMN municipalities TEXT NOT NULL DEFAULT '[]'")
    conn.execute(
        "UPDATE subscribers SET municipalities = '[]' WHERE municipalities IS NULL OR municipalities = ''"
    )
    conn.execute("CREATE INDEX IF NOT EXISTS idx_events_municipality ON events(municipality)")


def row_to_event(row: sqlite3.Row) -> dict[str, Any]:
    return {
        "uid": row["uid"],
        "title": row["title"],
        "org": row["org"],
        "start": row["start"],
        "end": row["end"],
        "all_day": bool(row["all_day"]),
        "location": row["location"] or "",
        "description": row["description"] or "",
        "source_url": row["source_url"] or "",
        "scope": row["scope"],
        "school_district": row["school_district"],
        "municipality": row["municipality"],
        "county": row["county"],
    }


def list_events(conn: sqlite3.Connection) -> list[dict[str, Any]]:
    rows = conn.execute("SELECT * FROM events ORDER BY start, title").fetchall()
    return [row_to_event(row) for row in rows]


def event_count(conn: sqlite3.Connection) -> int:
    return int(conn.execute("SELECT COUNT(*) FROM events").fetchone()[0])


def normalize_payload_event(raw: dict[str, Any]) -> dict[str, Any]:
    title = str(raw.get("title") or "").strip()
    org = str(raw.get("org") or "").strip()
    start = str(raw.get("start") or "").strip()
    if not title or not org or not start:
        raise ValueError("Each event requires title, org, and start")
    event = enrich_event(
        {
            "title": title,
            "org": org,
            "start": start,
            "end": raw.get("end"),
            "all_day": bool(raw.get("all_day")),
            "location": str(raw.get("location") or ""),
            "description": str(raw.get("description") or ""),
            "source_url": str(raw.get("source_url") or ""),
            "category": raw.get("category"),
            "county": raw.get("county"),
        }
    )
    event["uid"] = event_uid(org, start, title)
    if event["end"] in ("", None):
        event["end"] = None
    else:
        event["end"] = str(event["end"])
    return event


def replace_events(conn: sqlite3.Connection, payload: Iterable[dict[str, Any]]) -> int:
    events = [normalize_payload_event(item) for item in payload]
    with conn:
        conn.execute("DELETE FROM events")
        conn.executemany(
            """
            INSERT INTO events (
                uid, title, org, start, end, all_day, location, description,
                source_url, scope, school_district, municipality, county
            ) VALUES (
                :uid, :title, :org, :start, :end, :all_day, :location, :description,
                :source_url, :scope, :school_district, :municipality, :county
            )
            """,
            [
                {
                    **event,
                    "all_day": 1 if event["all_day"] else 0,
                }
                for event in events
            ],
        )
    return len(events)


def upsert_events(conn: sqlite3.Connection, payload: Iterable[dict[str, Any]]) -> int:
    events = [normalize_payload_event(item) for item in payload]
    with conn:
        conn.executemany(
            """
            INSERT INTO events (
                uid, title, org, start, end, all_day, location, description,
                source_url, scope, school_district, municipality, county
            ) VALUES (
                :uid, :title, :org, :start, :end, :all_day, :location, :description,
                :source_url, :scope, :school_district, :municipality, :county
            )
            ON CONFLICT(uid) DO UPDATE SET
                title=excluded.title,
                org=excluded.org,
                start=excluded.start,
                end=excluded.end,
                all_day=excluded.all_day,
                location=excluded.location,
                description=excluded.description,
                source_url=excluded.source_url,
                scope=excluded.scope,
                school_district=excluded.school_district,
                municipality=excluded.municipality,
                county=excluded.county
            """,
            [{**event, "all_day": 1 if event["all_day"] else 0} for event in events],
        )
    return len(events)


def _meta(conn: sqlite3.Connection, key: str) -> str | None:
    row = conn.execute("SELECT value FROM app_meta WHERE key = ?", (key,)).fetchone()
    return row[0] if row else None


def seed_if_empty(conn: sqlite3.Connection, seed_path: Path | None = None) -> int:
    """Load seed events when the database is empty or the bundled seed version changed.

    Subscriber rows are left in place so existing digest tokens keep working.
    """
    path = seed_path or SEED_PATH
    current = _meta(conn, "seed_version")
    if event_count(conn) > 0 and current == SEED_VERSION:
        return event_count(conn)
    payload = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(payload, list):
        raise ValueError("Seed file must contain a JSON array of events")
    count = replace_events(conn, payload)
    with conn:
        conn.execute(
            """
            INSERT INTO app_meta (key, value) VALUES ('seed_version', ?)
            ON CONFLICT(key) DO UPDATE SET value = excluded.value
            """,
            (SEED_VERSION,),
        )
    return count


def _subscriber_from_row(row: sqlite3.Row) -> dict[str, Any]:
    return {
        "id": row["id"],
        "token": row["token"],
        "email": row["email"],
        "first_name": row["first_name"] or "",
        "counties": json.loads(row["counties"]),
        "school_districts": json.loads(row["school_districts"]),
        "municipalities": json.loads(row["municipalities"] or "[]"),
        "include_ssd": bool(row["include_ssd"]),
        "include_metro": bool(row["include_metro"]),
        "created_at": row["created_at"],
        "updated_at": row["updated_at"],
        "unsubscribed_at": row["unsubscribed_at"],
        "active": row["unsubscribed_at"] is None,
    }


def get_subscriber_by_token(conn: sqlite3.Connection, token: str) -> dict[str, Any] | None:
    row = conn.execute("SELECT * FROM subscribers WHERE token = ?", (token,)).fetchone()
    return _subscriber_from_row(row) if row else None


def get_subscriber_by_email(conn: sqlite3.Connection, email: str) -> dict[str, Any] | None:
    row = conn.execute(
        "SELECT * FROM subscribers WHERE email = ?", (email.strip().lower(),)
    ).fetchone()
    return _subscriber_from_row(row) if row else None


def save_subscriber(
    conn: sqlite3.Connection,
    *,
    email: str,
    first_name: str,
    counties: list[str],
    school_districts: list[str],
    municipalities: list[str],
    include_ssd: bool,
    include_metro: bool,
    token: str,
) -> dict[str, Any]:
    now = utc_now()
    email_n = email.strip().lower()
    existing = get_subscriber_by_email(conn, email_n)
    with conn:
        if existing:
            conn.execute(
                """
                UPDATE subscribers SET
                    first_name = ?,
                    counties = ?,
                    school_districts = ?,
                    municipalities = ?,
                    include_ssd = ?,
                    include_metro = ?,
                    updated_at = ?,
                    unsubscribed_at = NULL
                WHERE email = ?
                """,
                (
                    first_name.strip(),
                    json.dumps(counties),
                    json.dumps(school_districts),
                    json.dumps(municipalities),
                    1 if include_ssd else 0,
                    1 if include_metro else 0,
                    now,
                    email_n,
                ),
            )
        else:
            conn.execute(
                """
                INSERT INTO subscribers (
                    token, email, first_name, counties, school_districts, municipalities,
                    include_ssd, include_metro, created_at, updated_at, unsubscribed_at
                ) VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, NULL)
                """,
                (
                    token,
                    email_n,
                    first_name.strip(),
                    json.dumps(counties),
                    json.dumps(school_districts),
                    json.dumps(municipalities),
                    1 if include_ssd else 0,
                    1 if include_metro else 0,
                    now,
                    now,
                ),
            )
    saved = get_subscriber_by_email(conn, email_n)
    assert saved is not None
    return saved


def update_subscriber_areas(
    conn: sqlite3.Connection,
    token: str,
    *,
    first_name: str | None,
    counties: list[str],
    school_districts: list[str],
    municipalities: list[str],
    include_ssd: bool,
    include_metro: bool,
) -> dict[str, Any] | None:
    existing = get_subscriber_by_token(conn, token)
    if not existing:
        return None
    now = utc_now()
    with conn:
        conn.execute(
            """
            UPDATE subscribers SET
                first_name = COALESCE(?, first_name),
                counties = ?,
                school_districts = ?,
                municipalities = ?,
                include_ssd = ?,
                include_metro = ?,
                updated_at = ?,
                unsubscribed_at = NULL
            WHERE token = ?
            """,
            (
                first_name.strip() if first_name is not None else None,
                json.dumps(counties),
                json.dumps(school_districts),
                json.dumps(municipalities),
                1 if include_ssd else 0,
                1 if include_metro else 0,
                now,
                token,
            ),
        )
    return get_subscriber_by_token(conn, token)


def unsubscribe(conn: sqlite3.Connection, token: str) -> dict[str, Any] | None:
    existing = get_subscriber_by_token(conn, token)
    if not existing:
        return None
    if existing["unsubscribed_at"]:
        return existing
    now = utc_now()
    with conn:
        conn.execute(
            "UPDATE subscribers SET unsubscribed_at = ?, updated_at = ? WHERE token = ?",
            (now, now, token),
        )
    return get_subscriber_by_token(conn, token)


def list_active_subscribers(conn: sqlite3.Connection) -> list[dict[str, Any]]:
    rows = conn.execute(
        "SELECT * FROM subscribers WHERE unsubscribed_at IS NULL ORDER BY created_at"
    ).fetchall()
    return [_subscriber_from_row(row) for row in rows]
