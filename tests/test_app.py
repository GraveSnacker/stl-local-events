import json
import os
import sqlite3
from pathlib import Path

import pytest

from stl_events.app import create_app
from stl_events.catalog import (
    COUNTIES,
    DISTRICT_ORGS,
    METRO_ORGS,
    MUNICIPALITIES,
    MUNICIPALITY_ORGS,
    ORG_INDEX,
    SCHOOL_DISTRICTS,
    STL_CITY_WARDS,
    load_sources,
)
from stl_events.ics import event_uid, render_calendar
from stl_events.mapping import enrich_event, map_org

ROOT = Path(__file__).resolve().parent.parent
SEED = json.loads((ROOT / "data" / "events.json").read_text(encoding="utf-8"))
SOURCES = json.loads((ROOT / "data" / "new_counties_sources.json").read_text(encoding="utf-8"))
OUTLYING_SOURCES = json.loads((ROOT / "data" / "outlying_counties_sources.json").read_text(encoding="utf-8"))
CITY_WARD_SOURCES = json.loads((ROOT / "data" / "stl_city_wards_sources.json").read_text(encoding="utf-8"))
ADMIN_KEY = "test-admin-key"
EVENT_COUNT = 467


@pytest.fixture()
def app(tmp_path, monkeypatch):
    db_path = tmp_path / "test.db"
    monkeypatch.setenv("DATABASE_PATH", str(db_path))
    monkeypatch.setenv("ADMIN_API_KEY", ADMIN_KEY)
    application = create_app(
        {"TESTING": True, "DATABASE_PATH": str(db_path), "ADMIN_API_KEY": ADMIN_KEY}
    )
    return application


@pytest.fixture()
def client(app):
    return app.test_client()


def test_seed_maps_all_orgs(client):
    health = client.get("/health").get_json()
    assert health["ok"] is True
    assert health["events"] == EVENT_COUNT
    orgs = {event["org"] for event in SEED}
    for event in SEED:
        meta = enrich_event(event)
        assert meta["scope"] in {"school_district", "county", "city_council", "metro"}
        assert meta["county"] in set(COUNTIES) | {"metro"}
    for org in orgs:
        meta = map_org(org)
        assert meta["scope"] in {"school_district", "county", "city_council", "metro"}


def test_new_counties_and_catalog_coverage(client):
    home = client.get("/")
    assert home.status_code == 200
    for name in [
        b"Jefferson County, MO",
        b"Madison County, IL",
        b"St. Clair County, IL",
        b"Monroe County, IL",
        b"Jersey County, IL",
        b"Macoupin County, IL",
        b"Fox C-6",
        b"Carlinville CUSD 1",
        b"Arnold",
        b"No upcoming meetings posted yet",
    ]:
        assert name in home.data
    assert len(COUNTIES) == 15
    source_districts = [item["entity"] for item in SOURCES if item["category"] == "school_district"]
    source_munis = [item["entity"] for item in SOURCES if item["category"] == "city_council"]
    assert len(source_districts) == 42
    assert len(source_munis) == 38
    assert "fox-c-6" in SCHOOL_DISTRICTS
    assert "arnold" in MUNICIPALITIES


def test_outlying_counties_and_catalog_coverage(client):
    home = client.get("/")
    assert home.status_code == 200
    for name in [
        b"Franklin County, MO",
        b"Lincoln County, MO",
        b"Warren County, MO",
        b"Clinton County, IL",
        b"Bond County, IL",
        b"Calhoun County, IL",
        b"Washington, MO",
        b"Troy, MO",
        b"Carlyle CUSD 1",
        b"all 15 St. Louis metro MSA counties",
        b"No upcoming meetings posted yet",
    ]:
        assert name in home.data
    assert len(COUNTIES) == 15
    assert len(OUTLYING_SOURCES) == 77
    assert len(load_sources()) == len(SOURCES) + 77 + 15
    source_districts = [item["entity"] for item in OUTLYING_SOURCES if item["category"] == "school_district"]
    source_munis = [item["entity"] for item in OUTLYING_SOURCES if item["category"] == "city_council"]
    source_counties = [item["entity"] for item in OUTLYING_SOURCES if item["category"] == "county_board"]
    source_gops = [item["entity"] for item in OUTLYING_SOURCES if item["category"] == "conservative_org"]
    assert len(source_districts) == 33
    assert len(source_munis) == 32
    assert len(source_counties) == 6
    assert len(source_gops) == 6
    for entity in source_districts:
        assert entity in DISTRICT_ORGS
        assert DISTRICT_ORGS[entity] in SCHOOL_DISTRICTS
    for entity in source_munis:
        assert entity in MUNICIPALITY_ORGS
        assert MUNICIPALITY_ORGS[entity] in MUNICIPALITIES
    for entity in source_counties:
        assert entity in ORG_INDEX
        assert ORG_INDEX[entity]["scope"] == "county"
    for entity in source_gops:
        assert entity in METRO_ORGS
        meta = map_org(entity, category="conservative_org")
        assert meta["scope"] == "metro"
    assert "washington-mo" in SCHOOL_DISTRICTS
    assert "troy-mo" in MUNICIPALITIES
    assert "pacific" in MUNICIPALITIES
    feeds = client.get("/feeds")
    assert feeds.status_code == 200
    assert b"/feeds/county/franklin-county.ics" in feeds.data
    assert b"/feeds/county/lincoln-county.ics" in feeds.data
    assert b"/feeds/sd/meramec-valley-r-iii.ics" in feeds.data
    assert b"/feeds/muni/washington-mo.ics" in feeds.data
    assert b"/feeds/muni/troy-mo.ics" in feeds.data


def test_stl_city_board_and_wards(client):
    home = client.get("/")
    assert home.status_code == 200
    assert b"St. Louis City Ward 1" in home.data
    assert b"St. Louis City Ward 14" in home.data
    assert b"No upcoming meetings posted yet" in home.data

    assert len(CITY_WARD_SOURCES) == 15
    assert CITY_WARD_SOURCES[0]["entity"] == "St. Louis City Board of Aldermen"
    assert [item["entity"] for item in CITY_WARD_SOURCES[1:]] == [
        f"St. Louis City Ward {n}" for n in range(1, 15)
    ]
    aldermen = map_org("St. Louis City Board of Aldermen", category="county_board", county_name="St. Louis City, MO")
    assert aldermen["scope"] == "county"
    assert aldermen["county"] == "st-louis-city"
    assert ORG_INDEX["St. Louis City Board of Aldermen"]["county"] == "st-louis-city"
    assert len(STL_CITY_WARDS) == 14
    for n in range(1, 15):
        slug = f"st-louis-city-ward-{n}"
        label = f"St. Louis City Ward {n}"
        assert MUNICIPALITIES[slug] == label
        assert MUNICIPALITY_ORGS[label] == slug
        meta = map_org(label, category="city_council", county_name="St. Louis City, MO")
        assert meta["scope"] == "city_council"
        assert meta["municipality"] == slug
        assert meta["county"] == "st-louis-city"

    city = client.get("/api/preview?county=st-louis-city&ssd=0&metro=0").get_json()
    assert city["count"] >= 15
    assert all(event["county"] == "st-louis-city" and event["scope"] == "county" for event in city["events"])
    assert any(event["org"] == "St. Louis City Board of Aldermen" for event in city["events"])

    county_feed = client.get("/feeds/county/st-louis-city.ics")
    assert county_feed.status_code == 200
    county_body = county_feed.get_data(as_text=True)
    assert county_body.count("BEGIN:VEVENT") == 15
    assert "St. Louis City Board of Aldermen" in county_body
    assert "Full Board of Aldermen Meeting" in county_body

    metro = client.get("/feeds/metro.ics").get_data(as_text=True)
    assert "City of St. Louis Monthly Meeting" in metro
    assert "20270401T190000" in metro
    assert "3710 Hampton Avenue" in metro

    feeds = client.get("/feeds")
    assert feeds.status_code == 200
    assert b"/feeds/county/st-louis-city.ics" in feeds.data
    for n in range(1, 15):
        slug = f"st-louis-city-ward-{n}"
        ward_feed = client.get(f"/feeds/muni/{slug}.ics")
        assert ward_feed.status_code == 200
        assert ward_feed.get_data(as_text=True).count("BEGIN:VEVENT") == 0
        assert f"/feeds/muni/{slug}.ics".encode() in feeds.data
        preview = client.get(f"/api/preview?muni={slug}&ssd=0&metro=0").get_json()
        assert preview["count"] == 0

    ward_one = client.get("/api/places?q=Ward 1").get_json()["results"]
    assert ward_one[0]["county"] == "st-louis-city"
    assert ward_one[0]["municipalities"] == ["st-louis-city-ward-1"]
    ward_ten = client.get("/api/places?q=Ward 10").get_json()["results"]
    assert ward_ten[0]["municipalities"] == ["st-louis-city-ward-10"]
    holly = client.get("/api/places?q=Holly Hills").get_json()["results"]
    assert "st-louis-city-ward-1" in holly[0]["municipalities"]


def test_kirkwood_filter_and_preview(client):
    preview = client.get("/api/preview?sd=kirkwood&ssd=0&metro=0").get_json()
    assert preview["count"] >= 1
    assert all(event["school_district"] == "kirkwood" for event in preview["events"])
    assert all("CT" in event["when_label"] or "Central Time" in event["when_label"] for event in preview["events"])
    ics = client.get("/cal.ics?sd=kirkwood&ssd=0&metro=0")
    assert ics.status_code == 200
    assert ics.headers["Content-Type"].startswith("text/calendar")
    body = ics.get_data(as_text=True)
    assert "BEGIN:VCALENDAR" in body
    assert "TZID:America/Chicago" in body
    assert "X-WR-CALNAME:STL Local Events" in body
    assert "VALUE=DATE" in body
    assert "\r\n" in body


def test_illinois_and_city_council_filters(client):
    jefferson = client.get("/api/preview?county=jefferson-county&ssd=0&metro=0").get_json()
    assert jefferson["count"] >= 1
    assert all(event["county"] == "jefferson-county" and event["scope"] == "county" for event in jefferson["events"])

    carlinville = client.get("/cal.ics?sd=carlinville-cusd-1&ssd=0&metro=0").get_data(as_text=True)
    assert "Carlinville CUSD 1" in carlinville
    assert "Kirkwood School District" not in carlinville

    arnold = client.get("/api/preview?muni=arnold&ssd=0&metro=0").get_json()
    assert arnold["count"] >= 1
    assert all(event["municipality"] == "arnold" for event in arnold["events"])
    arnold_ics = client.get("/feeds/muni/arnold.ics")
    assert arnold_ics.status_code == 200
    assert arnold_ics.headers["Content-Type"].startswith("text/calendar")
    assert "City of Arnold" in arnold_ics.get_data(as_text=True)

    empty = client.get("/feeds/sd/fox-c-6.ics")
    assert empty.status_code == 200
    assert empty.get_data(as_text=True).count("BEGIN:VEVENT") == 0
    feeds = client.get("/feeds")
    assert b"/feeds/county/jefferson-county.ics" in feeds.data
    assert b"/feeds/sd/waterloo-cusd-5.ics" in feeds.data
    assert b"/feeds/muni/belleville.ics" in feeds.data
    assert b"No upcoming meetings posted yet" in feeds.data


def test_outlying_county_and_entity_filters(client):
    franklin = client.get("/api/preview?county=franklin-county&ssd=0&metro=0").get_json()
    assert franklin["count"] >= 1
    assert all(event["county"] == "franklin-county" and event["scope"] == "county" for event in franklin["events"])

    lincoln = client.get("/api/preview?county=lincoln-county&ssd=0&metro=0").get_json()
    assert lincoln["count"] == 0

    washington = client.get("/api/preview?sd=washington-mo&ssd=0&metro=0").get_json()
    assert washington["count"] >= 1
    assert all(event["school_district"] == "washington-mo" for event in washington["events"])

    troy_mo = client.get("/api/preview?muni=troy-mo&ssd=0&metro=0").get_json()
    assert troy_mo["count"] >= 1
    assert all(event["municipality"] == "troy-mo" for event in troy_mo["events"])
    troy_il = client.get("/api/preview?muni=troy&ssd=0&metro=0").get_json()
    assert troy_il["count"] >= 1
    assert all(event["municipality"] == "troy" for event in troy_il["events"])

    union = client.get("/api/preview?muni=union-mo&ssd=0&metro=0").get_json()
    assert union["count"] >= 1
    assert all(event["municipality"] == "union-mo" for event in union["events"])

    empty_district = client.get("/feeds/sd/union-r-xi.ics")
    assert empty_district.status_code == 200
    assert empty_district.get_data(as_text=True).count("BEGIN:VEVENT") == 0
    empty_muni = client.get("/feeds/muni/hardin.ics")
    assert empty_muni.status_code == 200
    calhoun = client.get("/feeds/county/calhoun-county.ics")
    assert calhoun.status_code == 200
    assert "Calhoun County Board of Commissioners" in calhoun.get_data(as_text=True)
    clinton = client.get("/feeds/county/clinton-county.ics").get_data(as_text=True)
    assert "Clinton County Board" in clinton
    home = client.get("/?county=warren-county&sd=warren-county-r-iii&muni=warrenton&ssd=0&metro=0")
    assert home.status_code == 200


def test_ssd_and_county_feeds(client):
    county = client.get("/feeds/county/st-louis-county.ics").get_data(as_text=True)
    assert "St. Louis County Council" in county
    assert "Kirkwood School District" not in county
    ssd = client.get("/feeds/sd/ssd.ics").get_data(as_text=True)
    assert "Special School District" in ssd
    metro = client.get("/feeds/metro.ics").get_data(as_text=True)
    assert "Federalist Society" in metro
    assert "Jefferson County Republican Club" in metro
    all_feed = client.get("/feeds/all.ics").get_data(as_text=True)
    assert all_feed.count("BEGIN:VEVENT") == EVENT_COUNT


def test_default_duration_and_stable_uid():
    event = {
        "title": "Council Committee of the Whole Meeting",
        "org": "St. Louis County Council",
        "start": "2026-12-01T15:00:00-06:00",
        "end": None,
        "all_day": False,
        "location": "Conference Room",
        "description": "Committee meeting.",
        "source_url": "https://example.test/meeting",
    }
    ics = render_calendar([event], cal_name="STL Local Events — Test")
    uid = event_uid(event["org"], event["start"], event["title"])
    assert f"UID:{uid}" in ics
    assert "DTSTART;TZID=America/Chicago:20261201T150000" in ics
    assert "DTEND;TZID=America/Chicago:20261201T160000" in ics
    again = render_calendar([event], cal_name="STL Local Events — Test")
    assert uid in again


def test_all_day_ics():
    event = {
        "title": "Board of Education Work Session",
        "org": "Kirkwood School District",
        "start": "2027-01-12",
        "end": None,
        "all_day": True,
        "location": "Board room",
        "description": "Time unpublished.",
        "source_url": "https://example.test/kirkwood",
    }
    ics = render_calendar([event], cal_name="Kirkwood")
    assert "DTSTART;VALUE=DATE:20270112" in ics
    assert "DTEND;VALUE=DATE:20270113" in ics


def test_subscribe_manage_unsubscribe_persist(client):
    payload = {
        "email": "neighbor@example.com",
        "first_name": "Alex",
        "counties": ["jefferson-county"],
        "school_districts": ["festus-r-vi"],
        "municipalities": ["festus"],
        "include_ssd": False,
        "include_metro": True,
    }
    created = client.post("/api/subscribe", json=payload)
    assert created.status_code == 200
    data = created.get_json()
    token = data["token"]
    assert data["selection"]["municipalities"] == ["festus"]

    listed = client.get("/api/subscribers", headers={"Authorization": f"Bearer {ADMIN_KEY}"})
    body = listed.get_json()
    assert body["count"] == 1
    assert body["subscribers"][0]["municipalities"] == ["festus"]

    manage = client.get(f"/manage/{token}")
    assert manage.status_code == 200
    assert b"Festus" in manage.data

    updated = client.post(
        f"/api/manage/{token}",
        json={
            "counties": ["madison-county"],
            "school_districts": ["triad-cusd-2"],
            "municipalities": ["edwardsville"],
            "include_ssd": False,
            "include_metro": False,
            "first_name": "Alex",
        },
    )
    assert updated.status_code == 200
    cal = client.get(f"/cal/{token}.ics").get_data(as_text=True)
    assert "City of Edwardsville" in cal
    assert "City of Festus" not in cal

    unsub = client.post(f"/unsubscribe/{token}")
    assert unsub.status_code == 200
    gone = client.get(f"/cal/{token}.ics")
    assert gone.status_code == 410

    db_path = os.environ["DATABASE_PATH"]
    again = create_app(
        {"TESTING": True, "DATABASE_PATH": db_path, "ADMIN_API_KEY": ADMIN_KEY}
    )
    with again.test_client() as client2:
        health = client2.get("/health").get_json()
        assert health["events"] == EVENT_COUNT


def test_legacy_subscriber_migration(tmp_path, monkeypatch):
    db_path = tmp_path / "legacy.db"
    conn = sqlite3.connect(db_path)
    conn.executescript(
        """
        CREATE TABLE events (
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
            county TEXT NOT NULL
        );
        CREATE TABLE subscribers (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            token TEXT NOT NULL UNIQUE,
            email TEXT NOT NULL UNIQUE,
            first_name TEXT,
            counties TEXT NOT NULL,
            school_districts TEXT NOT NULL,
            include_ssd INTEGER NOT NULL DEFAULT 0,
            include_metro INTEGER NOT NULL DEFAULT 1,
            created_at TEXT NOT NULL,
            updated_at TEXT NOT NULL,
            unsubscribed_at TEXT
        );
        INSERT INTO subscribers (
            token, email, first_name, counties, school_districts,
            include_ssd, include_metro, created_at, updated_at
        ) VALUES (
            'legacy-token', 'legacy@example.com', 'Pat', '["st-louis-county"]', '["kirkwood"]',
            1, 1, '2026-12-01T00:00:00+00:00', '2026-12-01T00:00:00+00:00'
        );
        """
    )
    conn.commit()
    conn.close()

    monkeypatch.setenv("DATABASE_PATH", str(db_path))
    monkeypatch.setenv("ADMIN_API_KEY", ADMIN_KEY)
    application = create_app(
        {"TESTING": True, "DATABASE_PATH": str(db_path), "ADMIN_API_KEY": ADMIN_KEY}
    )
    with application.test_client() as client:
        health = client.get("/health").get_json()
        assert health["events"] == EVENT_COUNT
        assert health["subscribers"] == 1
        manage = client.get("/manage/legacy-token")
        assert manage.status_code == 200
        cal = client.get("/cal/legacy-token.ics").get_data(as_text=True)
        assert "Kirkwood School District" in cal
        listed = client.get("/api/subscribers", headers={"Authorization": f"Bearer {ADMIN_KEY}"}).get_json()
        assert listed["subscribers"][0]["email"] == "legacy@example.com"
        assert listed["subscribers"][0]["municipalities"] == []


def test_admin_auth_and_sync(client):
    denied = client.get("/api/subscribers")
    assert denied.status_code == 401
    replacement = SEED[:3]
    synced = client.post(
        "/api/events/sync",
        json=replacement,
        headers={"Authorization": f"Bearer {ADMIN_KEY}"},
    )
    assert synced.status_code == 200
    assert synced.get_json()["total"] == 3
    restored = client.post(
        "/api/events/sync",
        json={"mode": "replace", "events": SEED},
        headers={"Authorization": f"Bearer {ADMIN_KEY}"},
    )
    assert restored.status_code == 200
    assert client.get("/health").get_json()["events"] == EVENT_COUNT


def test_places_quick_picker(client):
    kirkwood = client.get("/api/places?q=Kirkwood").get_json()["results"]
    assert kirkwood[0]["county"] == "st-louis-county"
    assert "kirkwood" in kirkwood[0]["districts"]
    arnold = client.get("/api/places?q=Arnold").get_json()["results"]
    assert arnold[0]["county"] == "jefferson-county"
    assert "arnold" in arnold[0]["municipalities"]
    waterloo = client.get("/api/places?q=62298").get_json()["results"]
    assert any(item["county"] == "monroe-county" for item in waterloo)
    zip_hit = client.get("/api/places?q=63301").get_json()["results"]
    assert any(item["county"] == "st-charles-county" for item in zip_hit)
    washington = client.get("/api/places?q=Washington, MO").get_json()["results"]
    assert washington[0]["county"] == "franklin-county"
    assert "washington-mo" in washington[0]["municipalities"]
    carlyle = client.get("/api/places?q=62231").get_json()["results"]
    assert any(item["county"] == "clinton-county" for item in carlyle)
    troy_mo = client.get("/api/places?q=Troy, MO").get_json()["results"]
    assert any(item["county"] == "lincoln-county" and "troy-mo" in item["municipalities"] for item in troy_mo)
    hardin = client.get("/api/places?q=Hardin").get_json()["results"]
    assert any(item["county"] == "calhoun-county" for item in hardin)
    ward = client.get("/api/places?q=Ward 7").get_json()["results"]
    assert ward[0]["county"] == "st-louis-city"
    assert "st-louis-city-ward-7" in ward[0]["municipalities"]


def test_fresh_data_dir_seeds_database(tmp_path, monkeypatch):
    data_dir = tmp_path / "render-disk"
    monkeypatch.delenv("DATABASE_PATH", raising=False)
    monkeypatch.delenv("DB_PATH", raising=False)
    monkeypatch.setenv("DATA_DIR", str(data_dir))
    monkeypatch.setenv("ADMIN_API_KEY", ADMIN_KEY)
    application = create_app({"TESTING": True, "DATA_DIR": str(data_dir), "ADMIN_API_KEY": ADMIN_KEY})
    db_file = data_dir / "stl_events.db"
    assert db_file.exists()
    with application.test_client() as fresh:
        health = fresh.get("/health")
        assert health.status_code == 200
        assert health.get_json()["events"] == EVENT_COUNT
        home = fresh.get("/")
        assert home.status_code == 200


def test_pages_render(client):
    home = client.get("/")
    assert b"Municipality or ZIP" in home.data
    assert b"Municipality / city council" in home.data
    feeds = client.get("/feeds")
    assert b"/feeds/sd/kirkwood.ics" in feeds.data
    assert b"/feeds/all.ics" in feeds.data
