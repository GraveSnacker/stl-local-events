# STL Local Events

A neutral public directory of St. Louis-area school board meetings, county boards, city councils, and community civic events, with personalized calendar feeds and optional weekly email digest signup.

Covered counties: St. Louis City, St. Louis County, St. Charles County, Jefferson County (MO), Franklin County (MO), Lincoln County (MO), Warren County (MO), Madison County (IL), St. Clair County (IL), Monroe County (IL), Jersey County (IL), Macoupin County (IL), Clinton County (IL), Bond County (IL), and Calhoun County (IL) — all 15 St. Louis, MO-IL MSA counties.

## Run locally

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# set ADMIN_API_KEY in .env to a long random value
python app.py
```

The app listens on `0.0.0.0` and reads `PORT` (default `8080`). On start it creates or migrates the SQLite database, keeps existing subscribers, and seeds events from `data/events.json` when the database file is missing.

Database location, in priority order:

1. `DB_PATH` — full path to the SQLite file
2. `DATA_DIR` — directory that will contain `stl_events.db`
3. `DATABASE_PATH` — legacy local/test override
4. `data/stl_events.db`

## Render

- Runtime: Python
- Build command: `pip install -r requirements.txt`
- Start command: `gunicorn --workers 1 --bind 0.0.0.0:$PORT app:app`
- Health check path: `/health`
- Optional env vars: `ADMIN_API_KEY` (needed only for `/api/events/sync` and `/api/subscribers`), `DB_PATH` or `DATA_DIR` if a persistent disk is attached

On the free Render plan the filesystem is ephemeral, so the app reseeds the 467 events on each fresh boot. Attach a disk and set `DATA_DIR` if subscriber records need to survive deploys.

## Public routes

| Route | Purpose |
| --- | --- |
| `GET /` | Area picker, event preview, calendar subscribe buttons, optional email digest signup |
| `GET /feeds` | Direct `.ics` links for every county, school district, city council, St. Louis City ward, metro, and all-events feed |
| `GET /cal.ics?county=&sd=&muni=&ssd=&metro=` | Anonymous personalized calendar |
| `GET /cal/<token>.ics` | Saved subscriber calendar |
| `GET /manage/<token>` | Update a subscriber's areas |
| `GET /unsubscribe/<token>` | Unsubscribe from weekly digests |
| `GET /feeds/all.ics` | All events |
| `GET /feeds/metro.ics` | Metro-wide civic events |
| `GET /feeds/county/<slug>.ics` | County government meetings |
| `GET /feeds/sd/<slug>.ics` | One school district, including `ssd` |
| `GET /feeds/muni/<slug>.ics` | One municipality, city council, or St. Louis City ward |

## Admin API

Send `Authorization: Bearer $ADMIN_API_KEY`.

- `POST /api/events/sync` — replace or upsert events from the `events.json` format
- `GET /api/subscribers` — list active digest subscribers and their area selections

## Tests

```bash
pytest
```
