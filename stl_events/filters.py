"""Area selection parsing and event filtering."""

from __future__ import annotations

from datetime import date, datetime
from typing import Any, Iterable
from zoneinfo import ZoneInfo

from stl_events.mapping import COUNTIES, MUNICIPALITIES, SCHOOL_DISTRICTS, SSD_SLUG, municipality_label

CHICAGO = ZoneInfo("America/Chicago")


def _split_values(values: Iterable[str] | str | None) -> list[str]:
    if values is None:
        return []
    if isinstance(values, str):
        parts = values.split(",")
    else:
        parts = []
        for value in values:
            parts.extend(str(value).split(","))
    cleaned = []
    for part in parts:
        item = part.strip().lower()
        if item and item not in cleaned:
            cleaned.append(item)
    return cleaned


def parse_flag(value: Any, default: bool = False) -> bool:
    if value is None or value == "":
        return default
    if isinstance(value, bool):
        return value
    return str(value).strip().lower() in {"1", "true", "yes", "on"}


def parse_selection(
    *,
    counties: Iterable[str] | str | None = None,
    school_districts: Iterable[str] | str | None = None,
    municipalities: Iterable[str] | str | None = None,
    ssd: Any = None,
    metro: Any = None,
    metro_default: bool = True,
) -> dict[str, Any]:
    county_list = [c for c in _split_values(counties) if c in COUNTIES]
    district_list = [d for d in _split_values(school_districts) if d in SCHOOL_DISTRICTS]
    municipality_list = [m for m in _split_values(municipalities) if m in MUNICIPALITIES]
    include_ssd = parse_flag(ssd, default=False)
    include_metro = parse_flag(metro, default=metro_default)
    if SSD_SLUG in _split_values(school_districts):
        include_ssd = True
        district_list = [d for d in district_list if d != SSD_SLUG]
    return {
        "counties": county_list,
        "school_districts": district_list,
        "municipalities": municipality_list,
        "include_ssd": include_ssd,
        "include_metro": include_metro,
    }


def event_matches(event: dict[str, Any], selection: dict[str, Any]) -> bool:
    scope = event.get("scope")
    if scope == "metro":
        return bool(selection.get("include_metro"))
    if scope == "county":
        return event.get("county") in selection.get("counties", [])
    if scope == "city_council":
        return event.get("municipality") in selection.get("municipalities", [])
    if scope == "school_district":
        slug = event.get("school_district")
        if slug == SSD_SLUG:
            return bool(selection.get("include_ssd"))
        return slug in selection.get("school_districts", [])
    return False


def filter_events(events: Iterable[dict[str, Any]], selection: dict[str, Any]) -> list[dict[str, Any]]:
    matched = [event for event in events if event_matches(event, selection)]
    return sorted(matched, key=lambda event: (sort_key(event), event.get("title") or ""))


def parse_start(event: dict[str, Any]) -> datetime:
    raw = str(event.get("start") or "")
    if event.get("all_day") or "T" not in raw:
        day = date.fromisoformat(raw[:10])
        return datetime(day.year, day.month, day.day, tzinfo=CHICAGO)
    parsed = datetime.fromisoformat(raw)
    if parsed.tzinfo is None:
        parsed = parsed.replace(tzinfo=CHICAGO)
    return parsed.astimezone(CHICAGO)


def sort_key(event: dict[str, Any]) -> datetime:
    return parse_start(event)


def is_upcoming(event: dict[str, Any], now: datetime | None = None) -> bool:
    current = now or datetime.now(CHICAGO)
    start = parse_start(event)
    if event.get("all_day"):
        return start.date() >= current.date()
    end_raw = event.get("end")
    if end_raw:
        try:
            end = datetime.fromisoformat(str(end_raw))
            if end.tzinfo is None:
                end = end.replace(tzinfo=CHICAGO)
            return end.astimezone(CHICAGO) >= current
        except ValueError:
            pass
    return start >= current or start.date() == current.date() and start >= current.replace(
        hour=0, minute=0, second=0, microsecond=0
    )


def upcoming_events(
    events: Iterable[dict[str, Any]], now: datetime | None = None
) -> list[dict[str, Any]]:
    current = now or datetime.now(CHICAGO)
    kept = []
    for event in events:
        start = parse_start(event)
        if event.get("all_day"):
            if start.date() >= current.date():
                kept.append(event)
            continue
        end_raw = event.get("end")
        if end_raw:
            try:
                end = datetime.fromisoformat(str(end_raw))
                if end.tzinfo is None:
                    end = end.replace(tzinfo=CHICAGO)
                if end.astimezone(CHICAGO) >= current:
                    kept.append(event)
                continue
            except ValueError:
                pass
        if start >= current:
            kept.append(event)
    return kept


def selection_query(selection: dict[str, Any]) -> str:
    from urllib.parse import urlencode

    params: list[tuple[str, str]] = []
    if selection.get("counties"):
        params.append(("county", ",".join(selection["counties"])))
    if selection.get("school_districts"):
        params.append(("sd", ",".join(selection["school_districts"])))
    if selection.get("municipalities"):
        params.append(("muni", ",".join(selection["municipalities"])))
    params.append(("ssd", "1" if selection.get("include_ssd") else "0"))
    params.append(("metro", "1" if selection.get("include_metro") else "0"))
    return urlencode(params)


def calendar_name(selection: dict[str, Any] | None = None, fallback: str = "All Events") -> str:
    if not selection:
        return f"STL Local Events — {fallback}"
    parts: list[str] = []
    for slug in selection.get("counties") or []:
        parts.append(COUNTIES.get(slug, slug))
    for slug in selection.get("school_districts") or []:
        parts.append(f"{SCHOOL_DISTRICTS.get(slug, slug)} Schools")
    for slug in selection.get("municipalities") or []:
        parts.append(municipality_label(slug))
    if selection.get("include_ssd"):
        parts.append("SSD")
    if selection.get("include_metro"):
        parts.append("Metro civic")
    if not parts:
        return "STL Local Events — No areas selected"
    return "STL Local Events — " + ", ".join(parts)
