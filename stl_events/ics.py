"""RFC 5545 iCalendar generation for STL Local Events."""

from __future__ import annotations

import hashlib
from datetime import date, datetime, timedelta, timezone
from typing import Any, Iterable
from zoneinfo import ZoneInfo

CHICAGO = ZoneInfo("America/Chicago")
PRODID = "-//STL Local Events//EN"
UID_DOMAIN = "stl-local-events"

VTIMEZONE = """BEGIN:VTIMEZONE
TZID:America/Chicago
BEGIN:DAYLIGHT
TZOFFSETFROM:-0600
TZOFFSETTO:-0500
TZNAME:CDT
DTSTART:19700308T020000
RRULE:FREQ=YEARLY;BYMONTH=3;BYDAY=2SU
END:DAYLIGHT
BEGIN:STANDARD
TZOFFSETFROM:-0500
TZOFFSETTO:-0600
TZNAME:CST
DTSTART:19701101T020000
RRULE:FREQ=YEARLY;BYMONTH=11;BYDAY=1SU
END:STANDARD
END:VTIMEZONE"""


def event_uid(org: str, start: str, title: str) -> str:
    material = f"{org.strip()}|{start.strip()}|{title.strip()}".encode("utf-8")
    digest = hashlib.sha256(material).hexdigest()[:32]
    return f"{digest}@{UID_DOMAIN}"


def escape_text(value: str) -> str:
    return (
        (value or "")
        .replace("\\", "\\\\")
        .replace(";", "\\;")
        .replace(",", "\\,")
        .replace("\r\n", "\\n")
        .replace("\n", "\\n")
        .replace("\r", "\\n")
    )


def fold_line(line: str) -> str:
    raw = line.encode("utf-8")
    if len(raw) <= 75:
        return line
    chunks: list[bytes] = []
    remaining = raw
    first = True
    while remaining:
        limit = 75 if first else 74
        if len(remaining) <= limit:
            chunks.append(remaining)
            break
        cut = limit
        while cut > 0 and (remaining[cut] & 0xC0) == 0x80:
            cut -= 1
        if cut == 0:
            cut = limit
        chunks.append(remaining[:cut])
        remaining = remaining[cut:]
        first = False
    encoded = [chunks[0].decode("utf-8")]
    encoded.extend(" " + chunk.decode("utf-8") for chunk in chunks[1:])
    return "\r\n".join(encoded)


def _parse_local(value: str, all_day: bool) -> datetime | date:
    if all_day or "T" not in value:
        return date.fromisoformat(value[:10])
    parsed = datetime.fromisoformat(value)
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=CHICAGO)
    return parsed.astimezone(CHICAGO)


def _format_local(dt: datetime) -> str:
    return dt.strftime("%Y%m%dT%H%M%S")


def _format_date(day: date) -> str:
    return day.strftime("%Y%m%d")


def _utc_stamp(now: datetime | None = None) -> str:
    stamp = now or datetime.now(timezone.utc)
    if stamp.tzinfo is None:
        stamp = stamp.replace(tzinfo=timezone.utc)
    return stamp.astimezone(timezone.utc).strftime("%Y%m%dT%H%M%SZ")


def event_lines(event: dict[str, Any], dtstamp: str) -> list[str]:
    uid = event.get("uid") or event_uid(event["org"], event["start"], event["title"])
    all_day = bool(event.get("all_day"))
    start = _parse_local(str(event["start"]), all_day)
    lines = [
        "BEGIN:VEVENT",
        f"UID:{uid}",
        f"DTSTAMP:{dtstamp}",
    ]
    if all_day:
        assert isinstance(start, date) and not isinstance(start, datetime)
        end_raw = event.get("end")
        if end_raw:
            end_day = date.fromisoformat(str(end_raw)[:10])
            if end_day <= start:
                end_day = start + timedelta(days=1)
            else:
                # Treat a provided all-day end date as inclusive.
                end_day = end_day + timedelta(days=1)
        else:
            end_day = start + timedelta(days=1)
        lines.append(f"DTSTART;VALUE=DATE:{_format_date(start)}")
        lines.append(f"DTEND;VALUE=DATE:{_format_date(end_day)}")
    else:
        assert isinstance(start, datetime)
        end_raw = event.get("end")
        if end_raw:
            end = _parse_local(str(end_raw), False)
            assert isinstance(end, datetime)
            if end <= start:
                end = start + timedelta(hours=1)
        else:
            end = start + timedelta(hours=1)
        lines.append(f"DTSTART;TZID=America/Chicago:{_format_local(start)}")
        lines.append(f"DTEND;TZID=America/Chicago:{_format_local(end)}")

    summary = event.get("title") or "Untitled event"
    org = event.get("org") or ""
    if org:
        summary = f"{summary} ({org})"
    lines.append(f"SUMMARY:{escape_text(summary)}")

    location = (event.get("location") or "").strip()
    if location:
        lines.append(f"LOCATION:{escape_text(location)}")

    description_parts = []
    if org:
        description_parts.append(org)
    if event.get("description"):
        description_parts.append(str(event["description"]).strip())
    if event.get("source_url"):
        description_parts.append(f"Source: {event['source_url']}")
    description_parts.append("Times are listed in Central Time (America/Chicago).")
    lines.append(f"DESCRIPTION:{escape_text('\n'.join(description_parts))}")

    if event.get("source_url"):
        lines.append(f"URL:{escape_text(str(event['source_url']))}")
    if org:
        lines.append(f"CATEGORIES:{escape_text(org)}")
    lines.append("STATUS:CONFIRMED")
    lines.append("TRANSP:OPAQUE")
    lines.append("END:VEVENT")
    return lines


def render_calendar(
    events: Iterable[dict[str, Any]],
    *,
    cal_name: str,
    now: datetime | None = None,
) -> str:
    dtstamp = _utc_stamp(now)
    lines = [
        "BEGIN:VCALENDAR",
        "VERSION:2.0",
        f"PRODID:{PRODID}",
        "CALSCALE:GREGORIAN",
        "METHOD:PUBLISH",
        f"X-WR-CALNAME:{escape_text(cal_name)}",
        "X-WR-TIMEZONE:America/Chicago",
        "X-PUBLISHED-TTL:PT1H",
        "REFRESH-INTERVAL;VALUE=DURATION:PT1H",
    ]
    lines.extend(VTIMEZONE.splitlines())
    ordered = sorted(
        events,
        key=lambda event: (str(event.get("start") or ""), str(event.get("title") or "")),
    )
    for event in ordered:
        lines.extend(event_lines(event, dtstamp))
    lines.append("END:VCALENDAR")
    folded = [fold_line(line) for line in lines]
    return "\r\n".join(folded) + "\r\n"
