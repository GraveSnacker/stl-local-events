"""Flask routes for STL Local Events."""

from __future__ import annotations

import hmac
import os
import re
import secrets
from datetime import datetime
from functools import wraps
from pathlib import Path
from typing import Any, Callable
from urllib.parse import quote
from zoneinfo import ZoneInfo

from flask import (
    Flask,
    Response,
    abort,
    jsonify,
    redirect,
    render_template,
    request,
    url_for,
)

from stl_events import db
from stl_events.filters import (
    calendar_name,
    filter_events,
    parse_selection,
    selection_query,
    upcoming_events,
)
from stl_events.catalog import (
    DISTRICT_COUNTY,
    MUNICIPALITY_COUNTY,
    STL_CITY_WARDS,
    grouped_counties,
    grouped_districts,
    grouped_municipalities,
)
from stl_events.ics import render_calendar
from stl_events.mapping import (
    COUNTIES,
    MUNICIPALITIES,
    SCHOOL_DISTRICTS,
    SSD_NAME,
    county_label,
    district_label,
    municipality_label,
)
from stl_events.places import PLACES, search_places

ROOT = Path(__file__).resolve().parent.parent
CHICAGO = ZoneInfo("America/Chicago")
EMAIL_RE = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def load_dotenv(path: Path | None = None) -> None:
    env_path = path or (ROOT / ".env")
    if not env_path.exists():
        return
    for raw in env_path.read_text(encoding="utf-8").splitlines():
        line = raw.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        key = key.strip()
        value = value.strip().strip('"').strip("'")
        os.environ.setdefault(key, value)


def create_app(test_config: dict[str, Any] | None = None) -> Flask:
    load_dotenv()
    app = Flask(
        __name__,
        template_folder=str(ROOT / "templates"),
        static_folder=str(ROOT / "static"),
    )
    if test_config:
        app.config.update(test_config)
        if test_config.get("DATABASE_PATH"):
            os.environ["DATABASE_PATH"] = str(test_config["DATABASE_PATH"])
        if test_config.get("DB_PATH"):
            os.environ["DB_PATH"] = str(test_config["DB_PATH"])
        if test_config.get("DATA_DIR"):
            os.environ["DATA_DIR"] = str(test_config["DATA_DIR"])
        if "ADMIN_API_KEY" in test_config:
            os.environ["ADMIN_API_KEY"] = str(test_config["ADMIN_API_KEY"] or "")

    with db.connect() as conn:
        db.init_db(conn)
        db.seed_if_empty(conn)

    def get_conn():
        return db.connect()

    def current_selection(metro_default: bool = True) -> dict[str, Any]:
        source = request.values
        counties = request.args.getlist("county") or source.get("county") or source.get("counties")
        districts = (
            request.args.getlist("sd")
            or source.get("sd")
            or source.get("school_districts")
            or source.get("districts")
        )
        municipalities = (
            request.args.getlist("muni")
            or source.get("muni")
            or source.get("municipalities")
        )
        if request.is_json:
            payload = request.get_json(silent=True) or {}
            counties = payload.get("counties", counties)
            districts = payload.get("school_districts", districts)
            municipalities = payload.get("municipalities", municipalities)
            ssd = payload.get("include_ssd", payload.get("ssd", source.get("ssd")))
            metro = payload.get("include_metro", payload.get("metro", source.get("metro")))
        else:
            ssd = source.get("ssd")
            metro = source.get("metro")
        return parse_selection(
            counties=counties,
            school_districts=districts,
            municipalities=municipalities,
            ssd=ssd,
            metro=metro,
            metro_default=metro_default,
        )

    def public_base() -> str:
        return request.url_root.rstrip("/")

    def calendar_links(https_url: str, name: str) -> dict[str, str]:
        webcal = https_url.replace("https://", "webcal://").replace("http://", "webcal://")
        return {
            "https": https_url,
            "webcal": webcal,
            "google": "https://calendar.google.com/calendar/r?cid=" + quote(webcal, safe=""),
            "outlook": (
                "https://outlook.live.com/calendar/0/addfromweb?url="
                + quote(https_url, safe="")
                + "&name="
                + quote(name, safe="")
            ),
        }

    def format_when(event: dict[str, Any]) -> dict[str, str]:
        if event.get("all_day") or "T" not in str(event.get("start") or ""):
            day = datetime.fromisoformat(str(event["start"])[:10])
            return {
                "date_label": day.strftime("%A, %b %-d, %Y"),
                "time_label": "All day · Central Time",
                "when_label": day.strftime("%A, %b %-d, %Y") + " · All day (Central Time)",
            }
        start = datetime.fromisoformat(str(event["start"]))
        if start.tzinfo is None:
            start = start.replace(tzinfo=CHICAGO)
        start = start.astimezone(CHICAGO)
        time_label = start.strftime("%-I:%M %p CT")
        if event.get("end"):
            end = datetime.fromisoformat(str(event["end"]))
            if end.tzinfo is None:
                end = end.replace(tzinfo=CHICAGO)
            end = end.astimezone(CHICAGO)
            if end.date() == start.date():
                time_label = f"{start.strftime('%-I:%M %p')} – {end.strftime('%-I:%M %p')} CT"
            else:
                time_label = (
                    f"{start.strftime('%-I:%M %p')} CT – "
                    f"{end.strftime('%b %-d, %-I:%M %p')} CT"
                )
        else:
            time_label = start.strftime("%-I:%M %p CT") + " · end time not listed"
        return {
            "date_label": start.strftime("%A, %b %-d, %Y"),
            "time_label": time_label,
            "when_label": start.strftime("%A, %b %-d, %Y") + " · " + time_label,
        }

    def serialize_event(event: dict[str, Any]) -> dict[str, Any]:
        labels = format_when(event)
        return {
            **event,
            **labels,
            "scope_label": {
                "school_district": district_label(event.get("school_district"))
                or "School district",
                "county": county_label(event.get("county")),
                "city_council": municipality_label(event.get("municipality")) or "City council",
                "metro": "Metro civic",
            }.get(event.get("scope"), event.get("scope")),
        }

    def ics_response(body: str, filename: str) -> Response:
        response = Response(body, mimetype="text/calendar")
        response.headers["Content-Type"] = "text/calendar; charset=utf-8"
        response.headers["Content-Disposition"] = f'inline; filename="{filename}"'
        response.headers["Cache-Control"] = "no-cache"
        return response

    def require_admin(fn: Callable):
        @wraps(fn)
        def wrapper(*args, **kwargs):
            expected = os.environ.get("ADMIN_API_KEY") or ""
            if not expected:
                return jsonify({"error": "ADMIN_API_KEY is not configured"}), 503
            header = request.headers.get("Authorization", "")
            token = ""
            if header.lower().startswith("bearer "):
                token = header[7:].strip()
            if not token or not hmac.compare_digest(token, expected):
                return jsonify({"error": "Unauthorized"}), 401
            return fn(*args, **kwargs)

        return wrapper

    def catalog_counts() -> dict[str, dict[str, int]]:
        with get_conn() as conn:
            district_rows = conn.execute(
                """
                SELECT school_district, COUNT(*) AS n FROM events
                WHERE scope = 'school_district' AND school_district IS NOT NULL
                GROUP BY school_district
                """
            ).fetchall()
            municipality_rows = conn.execute(
                """
                SELECT municipality, COUNT(*) AS n FROM events
                WHERE scope = 'city_council' AND municipality IS NOT NULL
                GROUP BY municipality
                """
            ).fetchall()
        return {
            "districts": {row[0]: row[1] for row in district_rows},
            "municipalities": {row[0]: row[1] for row in municipality_rows},
        }

    def page_context(**extra: Any) -> dict[str, Any]:
        counts = catalog_counts()
        ctx = {
            "counties": COUNTIES,
            "county_groups": grouped_counties(),
            "districts": SCHOOL_DISTRICTS,
            "district_groups": grouped_districts(),
            "municipalities": MUNICIPALITIES,
            "municipality_groups": grouped_municipalities(),
            "district_counts": counts["districts"],
            "municipality_counts": counts["municipalities"],
            "ssd_name": SSD_NAME,
            "ssd_count": counts["districts"].get("ssd", 0),
        }
        ctx.update(extra)
        return ctx

    @app.get("/health")
    def health():
        with get_conn() as conn:
            return jsonify(
                {
                    "ok": True,
                    "events": db.event_count(conn),
                    "subscribers": len(db.list_active_subscribers(conn)),
                }
            )

    @app.get("/")
    def home():
        return render_template("index.html", **page_context(mode="signup", subscriber=None))

    @app.get("/feeds")
    def feeds_page():
        counts = catalog_counts()
        feeds = [
            {
                "group": "All listings",
                "name": "All events",
                "description": "Every listed meeting and civic event.",
                "path": "/feeds/all.ics",
                "empty": False,
            },
            {
                "group": "All listings",
                "name": "Metro-wide community and civic events",
                "description": "Regional civic and community listings, including county party and civic organizations.",
                "path": "/feeds/metro.ics",
                "empty": False,
            },
        ]
        for slug, label in COUNTIES.items():
            feeds.append(
                {
                    "group": "County government",
                    "name": f"{label} government",
                    "description": f"County or city government meetings for {label}.",
                    "path": f"/feeds/county/{slug}.ics",
                    "empty": False,
                    "search": f"{label} {slug}",
                }
            )
        for slug, label in SCHOOL_DISTRICTS.items():
            count = counts["districts"].get(slug, 0)
            county_name = COUNTIES.get(DISTRICT_COUNTY.get(slug, ""), "")
            feeds.append(
                {
                    "group": "School districts",
                    "name": f"{label} School District",
                    "description": (
                        f"Board and district meetings for {label}."
                        if count
                        else "No upcoming meetings posted yet. This feed will fill in when dates are published."
                    ),
                    "path": f"/feeds/sd/{slug}.ics",
                    "empty": count == 0,
                    "search": f"{label} {county_name} {slug}",
                }
            )
        feeds.append(
            {
                "group": "School districts",
                "name": SSD_NAME,
                "description": "Special School District of St. Louis County meetings.",
                    "path": "/feeds/sd/ssd.ics",
                    "empty": counts["districts"].get("ssd", 0) == 0,
                    "search": "SSD Special School District St. Louis County",
                }
            )
        for slug, label in MUNICIPALITIES.items():
            count = counts["municipalities"].get(slug, 0)
            county_name = COUNTIES.get(MUNICIPALITY_COUNTY.get(slug, ""), "")
            is_ward = slug in STL_CITY_WARDS
            feeds.append(
                {
                    "group": "St. Louis City wards" if is_ward else "City councils",
                    "name": label if is_ward else f"{label} city council",
                    "description": (
                        (
                            f"Ward meetings for {label}."
                            if is_ward
                            else f"Council and board meetings for {label}."
                        )
                        if count
                        else "No upcoming meetings posted yet. This feed will fill in when dates are published."
                    ),
                    "path": f"/feeds/muni/{slug}.ics",
                    "empty": count == 0,
                    "search": f"{label} {county_name} {slug}" + (" ward" if is_ward else ""),
                }
            )
        base = public_base()
        for feed in feeds:
            https = base + feed["path"]
            feed["links"] = calendar_links(https, f"STL Local Events — {feed['name']}")
        return render_template("feeds.html", **page_context(feeds=feeds))

    @app.get("/manage/<token>")
    def manage(token: str):
        with get_conn() as conn:
            subscriber = db.get_subscriber_by_token(conn, token)
        if not subscriber:
            abort(404)
        return render_template(
            "index.html",
            **page_context(mode="manage", subscriber=subscriber),
        )

    @app.get("/unsubscribe/<token>")
    def unsubscribe_page(token: str):
        with get_conn() as conn:
            subscriber = db.get_subscriber_by_token(conn, token)
        if not subscriber:
            abort(404)
        return render_template(
            "unsubscribe.html",
            **page_context(subscriber=subscriber, done=bool(subscriber.get("unsubscribed_at"))),
        )

    @app.post("/unsubscribe/<token>")
    def unsubscribe_submit(token: str):
        with get_conn() as conn:
            subscriber = db.unsubscribe(conn, token)
        if not subscriber:
            abort(404)
        return render_template(
            "unsubscribe.html",
            **page_context(subscriber=subscriber, done=True),
        )

    @app.get("/api/meta")
    def api_meta():
        return jsonify(
            {
                "counties": [{"slug": slug, "name": name} for slug, name in COUNTIES.items()],
                "school_districts": [
                    {"slug": slug, "name": name} for slug, name in SCHOOL_DISTRICTS.items()
                ],
                "municipalities": [
                    {"slug": slug, "name": name} for slug, name in MUNICIPALITIES.items()
                ],
                "ssd": {"slug": "ssd", "name": SSD_NAME},
                "timezone": "America/Chicago",
                "place_count": len(PLACES),
            }
        )

    @app.get("/api/places")
    def api_places():
        query = request.args.get("q", "")
        results = []
        for place in search_places(query):
            results.append(
                {
                    "name": place["name"],
                    "kind": place.get("kind"),
                    "county": place["county"],
                    "county_name": COUNTIES.get(place["county"], place["county"]),
                    "districts": place.get("districts") or [],
                    "district_names": [
                        SCHOOL_DISTRICTS[slug]
                        for slug in place.get("districts") or []
                        if slug in SCHOOL_DISTRICTS
                    ],
                    "municipalities": place.get("municipalities") or [],
                    "municipality_names": [
                        MUNICIPALITIES[slug]
                        for slug in place.get("municipalities") or []
                        if slug in MUNICIPALITIES
                    ],
                    "other_districts": place.get("other_districts") or [],
                    "zips": place.get("zips") or [],
                    "note": place.get("note") or "",
                    "include_ssd": place["county"] == "st-louis-county",
                }
            )
        return jsonify({"query": query, "results": results})

    @app.get("/api/preview")
    def api_preview():
        selection = current_selection(metro_default=True)
        with get_conn() as conn:
            events = upcoming_events(filter_events(db.list_events(conn), selection))
        query = selection_query(selection)
        https = f"{public_base()}/cal.ics?{query}"
        name = calendar_name(selection)
        return jsonify(
            {
                "selection": selection,
                "count": len(events),
                "calendar_name": name,
                "events": [serialize_event(event) for event in events],
                "calendar": calendar_links(https, name),
            }
        )

    @app.post("/api/subscribe")
    def api_subscribe():
        payload = request.get_json(silent=True) or {}
        email = str(payload.get("email") or "").strip()
        first_name = str(payload.get("first_name") or "").strip()
        if not EMAIL_RE.match(email):
            return jsonify({"error": "Enter a valid email address."}), 400
        selection = parse_selection(
            counties=payload.get("counties"),
            school_districts=payload.get("school_districts"),
            municipalities=payload.get("municipalities"),
            ssd=payload.get("include_ssd", payload.get("ssd")),
            metro=payload.get("include_metro", payload.get("metro")),
            metro_default=True,
        )
        token = secrets.token_urlsafe(24)
        with get_conn() as conn:
            subscriber = db.save_subscriber(
                conn,
                email=email,
                first_name=first_name,
                counties=selection["counties"],
                school_districts=selection["school_districts"],
                municipalities=selection["municipalities"],
                include_ssd=selection["include_ssd"],
                include_metro=selection["include_metro"],
                token=token,
            )
        https = f"{public_base()}/cal/{subscriber['token']}.ics"
        name = calendar_name(selection)
        return jsonify(
            {
                "ok": True,
                "token": subscriber["token"],
                "manage_url": f"{public_base()}/manage/{subscriber['token']}",
                "unsubscribe_url": f"{public_base()}/unsubscribe/{subscriber['token']}",
                "calendar": calendar_links(https, name),
                "selection": selection,
            }
        )

    @app.post("/api/manage/<token>")
    def api_manage(token: str):
        payload = request.get_json(silent=True) or {}
        selection = parse_selection(
            counties=payload.get("counties"),
            school_districts=payload.get("school_districts"),
            municipalities=payload.get("municipalities"),
            ssd=payload.get("include_ssd", payload.get("ssd")),
            metro=payload.get("include_metro", payload.get("metro")),
            metro_default=False,
        )
        first_name = payload.get("first_name")
        with get_conn() as conn:
            subscriber = db.update_subscriber_areas(
                conn,
                token,
                first_name=None if first_name is None else str(first_name),
                counties=selection["counties"],
                school_districts=selection["school_districts"],
                municipalities=selection["municipalities"],
                include_ssd=selection["include_ssd"],
                include_metro=selection["include_metro"],
            )
        if not subscriber:
            abort(404)
        https = f"{public_base()}/cal/{subscriber['token']}.ics"
        return jsonify(
            {
                "ok": True,
                "subscriber": {
                    "email": subscriber["email"],
                    "first_name": subscriber["first_name"],
                    "counties": subscriber["counties"],
                    "school_districts": subscriber["school_districts"],
                    "municipalities": subscriber["municipalities"],
                    "include_ssd": subscriber["include_ssd"],
                    "include_metro": subscriber["include_metro"],
                    "active": subscriber["active"],
                },
                "calendar": calendar_links(https, calendar_name(selection)),
            }
        )

    @app.get("/cal.ics")
    def anonymous_calendar():
        selection = current_selection(metro_default=True)
        with get_conn() as conn:
            events = filter_events(db.list_events(conn), selection)
        body = render_calendar(events, cal_name=calendar_name(selection))
        return ics_response(body, "stl-local-events.ics")

    @app.get("/cal/<token>.ics")
    def subscriber_calendar(token: str):
        with get_conn() as conn:
            subscriber = db.get_subscriber_by_token(conn, token)
            if not subscriber:
                abort(404)
            if subscriber.get("unsubscribed_at"):
                abort(410)
            selection = {
                "counties": subscriber["counties"],
                "school_districts": subscriber["school_districts"],
                "municipalities": subscriber["municipalities"],
                "include_ssd": subscriber["include_ssd"],
                "include_metro": subscriber["include_metro"],
            }
            events = filter_events(db.list_events(conn), selection)
        body = render_calendar(events, cal_name=calendar_name(selection))
        return ics_response(body, "stl-local-events.ics")

    def named_feed(events: list[dict[str, Any]], name: str, filename: str) -> Response:
        return ics_response(render_calendar(events, cal_name=name), filename)

    @app.get("/feeds/all.ics")
    def feed_all():
        with get_conn() as conn:
            events = db.list_events(conn)
        return named_feed(events, "STL Local Events — All Events", "stl-all-events.ics")

    @app.get("/feeds/metro.ics")
    def feed_metro():
        selection = parse_selection(metro=True, metro_default=True)
        with get_conn() as conn:
            events = filter_events(db.list_events(conn), selection)
        return named_feed(
            events,
            "STL Local Events — Metro-wide community and civic events",
            "stl-metro.ics",
        )

    @app.get("/feeds/county/<slug>.ics")
    def feed_county(slug: str):
        if slug not in COUNTIES:
            abort(404)
        selection = parse_selection(counties=[slug], metro=False, metro_default=False)
        with get_conn() as conn:
            events = filter_events(db.list_events(conn), selection)
        return named_feed(
            events,
            f"STL Local Events — {COUNTIES[slug]}",
            f"stl-{slug}.ics",
        )

    @app.get("/feeds/sd/<slug>.ics")
    def feed_district(slug: str):
        if slug == "ssd":
            selection = parse_selection(ssd=True, metro=False, metro_default=False)
            name = f"STL Local Events — {SSD_NAME}"
        elif slug in SCHOOL_DISTRICTS:
            selection = parse_selection(
                school_districts=[slug], metro=False, metro_default=False
            )
            name = f"STL Local Events — {SCHOOL_DISTRICTS[slug]} School District"
        else:
            abort(404)
        with get_conn() as conn:
            events = filter_events(db.list_events(conn), selection)
        return named_feed(events, name, f"stl-{slug}.ics")

    @app.get("/feeds/muni/<slug>.ics")
    def feed_municipality(slug: str):
        if slug not in MUNICIPALITIES:
            abort(404)
        selection = parse_selection(
            municipalities=[slug], metro=False, metro_default=False
        )
        with get_conn() as conn:
            events = filter_events(db.list_events(conn), selection)
        label = MUNICIPALITIES[slug]
        name = (
            f"STL Local Events — {label}"
            if slug in STL_CITY_WARDS
            else f"STL Local Events — {label} city council"
        )
        return named_feed(
            events,
            name,
            f"stl-{slug}.ics",
        )

    @app.post("/api/events/sync")
    @require_admin
    def api_sync():
        payload = request.get_json(silent=True)
        mode = "replace"
        if isinstance(payload, dict):
            mode = str(payload.get("mode") or "replace").lower()
            events = payload.get("events")
        else:
            events = payload
        if not isinstance(events, list):
            return jsonify({"error": "JSON payload must be an event array or {events: [...]}"}), 400
        try:
            with get_conn() as conn:
                if mode == "upsert":
                    count = db.upsert_events(conn, events)
                    total = db.event_count(conn)
                else:
                    count = db.replace_events(conn, events)
                    total = count
        except ValueError as exc:
            return jsonify({"error": str(exc)}), 400
        return jsonify({"ok": True, "mode": mode if mode == "upsert" else "replace", "written": count, "total": total})

    @app.get("/api/subscribers")
    @require_admin
    def api_subscribers():
        with get_conn() as conn:
            subscribers = db.list_active_subscribers(conn)
        public = []
        for item in subscribers:
            public.append(
                {
                    "email": item["email"],
                    "first_name": item["first_name"],
                    "token": item["token"],
                    "counties": item["counties"],
                    "school_districts": item["school_districts"],
                    "municipalities": item["municipalities"],
                    "include_ssd": item["include_ssd"],
                    "include_metro": item["include_metro"],
                    "created_at": item["created_at"],
                    "updated_at": item["updated_at"],
                    "manage_path": f"/manage/{item['token']}",
                    "unsubscribe_path": f"/unsubscribe/{item['token']}",
                    "calendar_path": f"/cal/{item['token']}.ics",
                }
            )
        return jsonify({"count": len(public), "subscribers": public})

    @app.errorhandler(404)
    def not_found(_error):
        if request.path.startswith("/api/"):
            return jsonify({"error": "Not found"}), 404
        return render_template("message.html", title="Page not found", message="That page is not available."), 404

    @app.errorhandler(410)
    def gone(_error):
        if request.path.startswith("/cal/"):
            return Response("This calendar subscription is no longer active.\r\n", status=410, mimetype="text/plain")
        return render_template("message.html", title="No longer available", message="This subscription is no longer active."), 410

    return app
