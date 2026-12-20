"""Map event organization names to civic scope metadata."""

from __future__ import annotations

from typing import Any

from stl_events.catalog import (
    COUNTIES,
    COUNTY_STATE,
    DISTRICT_COUNTY,
    MUNICIPALITIES,
    MUNICIPALITY_COUNTY,
    SCHOOL_DISTRICTS,
    SSD_NAME,
    SSD_SLUG,
    county_slug_from_name,
    map_org,
)

__all__ = [
    "COUNTIES",
    "COUNTY_STATE",
    "DISTRICT_COUNTY",
    "MUNICIPALITIES",
    "MUNICIPALITY_COUNTY",
    "SCHOOL_DISTRICTS",
    "SSD_NAME",
    "SSD_SLUG",
    "county_label",
    "district_label",
    "enrich_event",
    "map_org",
    "municipality_label",
]


def enrich_event(raw: dict[str, Any]) -> dict[str, Any]:
    meta = map_org(
        str(raw.get("org") or ""),
        category=raw.get("category"),
        county_name=raw.get("county"),
    )
    event = dict(raw)
    event["scope"] = meta["scope"]
    event["school_district"] = meta["school_district"]
    event["municipality"] = meta["municipality"]
    event["county"] = meta["county"] or county_slug_from_name(str(raw.get("county") or "")) or "metro"
    return event


def district_label(slug: str | None) -> str:
    if not slug:
        return ""
    if slug == SSD_SLUG:
        return "SSD"
    return SCHOOL_DISTRICTS.get(slug, slug)


def county_label(slug: str | None) -> str:
    if not slug or slug == "metro":
        return "Metro-wide"
    return COUNTIES.get(slug, slug)


def municipality_label(slug: str | None) -> str:
    if not slug:
        return ""
    return MUNICIPALITIES.get(slug, slug)
