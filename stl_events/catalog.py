"""County, school district, and municipality catalog for the metro directory."""

from __future__ import annotations

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOURCES_PATH = ROOT / "data" / "new_counties_sources.json"

COUNTIES = {
    "st-louis-city": "St. Louis City",
    "st-louis-county": "St. Louis County",
    "st-charles-county": "St. Charles County",
    "jefferson-county": "Jefferson County, MO",
    "madison-county": "Madison County, IL",
    "st-clair-county": "St. Clair County, IL",
    "monroe-county": "Monroe County, IL",
    "jersey-county": "Jersey County, IL",
    "macoupin-county": "Macoupin County, IL",
}

COUNTY_STATE = {
    "st-louis-city": "Missouri",
    "st-louis-county": "Missouri",
    "st-charles-county": "Missouri",
    "jefferson-county": "Missouri",
    "madison-county": "Illinois",
    "st-clair-county": "Illinois",
    "monroe-county": "Illinois",
    "jersey-county": "Illinois",
    "macoupin-county": "Illinois",
}

COUNTY_NAME_TO_SLUG = {
    "St. Louis City": "st-louis-city",
    "St. Louis County": "st-louis-county",
    "St. Louis County, MO": "st-louis-county",
    "St. Charles County": "st-charles-county",
    "St. Charles County, MO": "st-charles-county",
    "Jefferson County, MO": "jefferson-county",
    "Jefferson County": "jefferson-county",
    "Madison County, IL": "madison-county",
    "Madison County": "madison-county",
    "St. Clair County, IL": "st-clair-county",
    "St. Clair County": "st-clair-county",
    "Monroe County, IL": "monroe-county",
    "Monroe County": "monroe-county",
    "Jersey County, IL": "jersey-county",
    "Jersey County": "jersey-county",
    "Macoupin County, IL": "macoupin-county",
    "Macoupin County": "macoupin-county",
}

# Original St. Louis-area districts, plus every district in the six new counties.
SCHOOL_DISTRICTS = {
    "bayless": "Bayless",
    "brentwood": "Brentwood",
    "city-of-st-charles": "City of St. Charles",
    "clayton": "Clayton",
    "francis-howell": "Francis Howell",
    "hancock-place": "Hancock Place",
    "kirkwood": "Kirkwood",
    "ladue": "Ladue",
    "lindbergh": "Lindbergh",
    "mehlville": "Mehlville",
    "parkway": "Parkway",
    "rockwood": "Rockwood",
    "university-city": "University City",
    "valley-park": "Valley Park",
    "webster-groves": "Webster Groves",
    "wentzville": "Wentzville",
    "festus-r-vi": "Festus R-VI",
    "fox-c-6": "Fox C-6",
    "northwest-r-i": "Northwest R-I",
    "dunklin-r-v": "Dunklin R-V",
    "hillsboro-r-iii": "Hillsboro R-III",
    "windsor-c-1": "Windsor C-1",
    "de-soto-73": "De Soto 73",
    "grandview-r-ii": "Grandview R-II",
    "jefferson-county-r-vii": "Jefferson County R-VII",
    "crystal-city-47": "Crystal City 47",
    "triad-cusd-2": "Triad CUSD 2",
    "collinsville-cusd-10": "Collinsville CUSD 10",
    "bethalto-cusd-8": "Bethalto CUSD 8",
    "edwardsville-cusd-7": "Edwardsville CUSD 7",
    "granite-city-cusd-9": "Granite City CUSD 9",
    "alton-cusd-11": "Alton CUSD 11",
    "roxana-cusd-1": "Roxana CUSD 1",
    "highland-cusd-5": "Highland CUSD 5",
    "ofallon-thsd-203": "O'Fallon Township HSD 203",
    "belleville-thsd-201": "Belleville Township HSD 201",
    "freeburg-chsd-77": "Freeburg CHSD 77",
    "ofallon-ccsd-90": "O'Fallon CCSD 90",
    "belleville-sd-118": "Belleville SD 118",
    "mascoutah-cusd-19": "Mascoutah CUSD 19",
    "freeburg-ccsd-70": "Freeburg CCSD 70",
    "shiloh-village-sd-85": "Shiloh Village SD 85",
    "millstadt-ccsd-160": "Millstadt CCSD 160",
    "central-sd-104": "Central SD 104",
    "wolf-branch-sd-113": "Wolf Branch SD 113",
    "lebanon-cusd-9": "Lebanon CUSD 9",
    "dupo-cusd-196": "Dupo CUSD 196",
    "waterloo-cusd-5": "Waterloo CUSD 5",
    "columbia-cusd-4": "Columbia CUSD 4",
    "valmeyer-cusd-3": "Valmeyer CUSD 3",
    "jersey-cusd-100": "Jersey CUSD 100",
    "carlinville-cusd-1": "Carlinville CUSD 1",
    "staunton-cusd-6": "Staunton CUSD 6",
    "gillespie-cusd-7": "Gillespie CUSD 7",
    "southwestern-cusd-9": "Southwestern CUSD 9",
    "bunker-hill-cusd-8": "Bunker Hill CUSD 8",
    "mt-olive-cusd-5": "Mt. Olive CUSD 5",
    "north-mac-cusd-34": "North Mac CUSD 34",
}

SSD_SLUG = "ssd"
SSD_NAME = "Special School District of St. Louis County (SSD)"

DISTRICT_COUNTY = {
    "bayless": "st-louis-county",
    "brentwood": "st-louis-county",
    "city-of-st-charles": "st-charles-county",
    "clayton": "st-louis-county",
    "francis-howell": "st-charles-county",
    "hancock-place": "st-louis-county",
    "kirkwood": "st-louis-county",
    "ladue": "st-louis-county",
    "lindbergh": "st-louis-county",
    "mehlville": "st-louis-county",
    "parkway": "st-louis-county",
    "rockwood": "st-louis-county",
    "university-city": "st-louis-county",
    "valley-park": "st-louis-county",
    "webster-groves": "st-louis-county",
    "wentzville": "st-charles-county",
    "ssd": "st-louis-county",
    "festus-r-vi": "jefferson-county",
    "fox-c-6": "jefferson-county",
    "northwest-r-i": "jefferson-county",
    "dunklin-r-v": "jefferson-county",
    "hillsboro-r-iii": "jefferson-county",
    "windsor-c-1": "jefferson-county",
    "de-soto-73": "jefferson-county",
    "grandview-r-ii": "jefferson-county",
    "jefferson-county-r-vii": "jefferson-county",
    "crystal-city-47": "jefferson-county",
    "triad-cusd-2": "madison-county",
    "collinsville-cusd-10": "madison-county",
    "bethalto-cusd-8": "madison-county",
    "edwardsville-cusd-7": "madison-county",
    "granite-city-cusd-9": "madison-county",
    "alton-cusd-11": "madison-county",
    "roxana-cusd-1": "madison-county",
    "highland-cusd-5": "madison-county",
    "ofallon-thsd-203": "st-clair-county",
    "belleville-thsd-201": "st-clair-county",
    "freeburg-chsd-77": "st-clair-county",
    "ofallon-ccsd-90": "st-clair-county",
    "belleville-sd-118": "st-clair-county",
    "mascoutah-cusd-19": "st-clair-county",
    "freeburg-ccsd-70": "st-clair-county",
    "shiloh-village-sd-85": "st-clair-county",
    "millstadt-ccsd-160": "st-clair-county",
    "central-sd-104": "st-clair-county",
    "wolf-branch-sd-113": "st-clair-county",
    "lebanon-cusd-9": "st-clair-county",
    "dupo-cusd-196": "st-clair-county",
    "waterloo-cusd-5": "monroe-county",
    "columbia-cusd-4": "monroe-county",
    "valmeyer-cusd-3": "monroe-county",
    "jersey-cusd-100": "jersey-county",
    "carlinville-cusd-1": "macoupin-county",
    "staunton-cusd-6": "macoupin-county",
    "gillespie-cusd-7": "macoupin-county",
    "southwestern-cusd-9": "macoupin-county",
    "bunker-hill-cusd-8": "macoupin-county",
    "mt-olive-cusd-5": "macoupin-county",
    "north-mac-cusd-34": "macoupin-county",
}

MUNICIPALITIES = {
    "arnold": "Arnold",
    "festus": "Festus",
    "byrnes-mill": "Byrnes Mill",
    "pevely": "Pevely",
    "crystal-city": "Crystal City",
    "de-soto": "De Soto",
    "hillsboro": "Hillsboro",
    "herculaneum": "Herculaneum",
    "edwardsville": "Edwardsville",
    "glen-carbon": "Glen Carbon",
    "troy": "Troy",
    "highland": "Highland, IL",
    "granite-city": "Granite City",
    "collinsville": "Collinsville",
    "alton": "Alton",
    "maryville": "Maryville",
    "wood-river": "Wood River",
    "bethalto": "Bethalto",
    "belleville": "Belleville",
    "ofallon-il": "O'Fallon, IL",
    "mascoutah": "Mascoutah",
    "lebanon": "Lebanon, IL",
    "fairview-heights": "Fairview Heights",
    "swansea": "Swansea",
    "shiloh": "Shiloh",
    "freeburg": "Freeburg",
    "millstadt": "Millstadt",
    "waterloo": "Waterloo, IL",
    "columbia-il": "Columbia, IL",
    "valmeyer": "Valmeyer",
    "jerseyville": "Jerseyville",
    "grafton": "Grafton",
    "carlinville": "Carlinville",
    "staunton": "Staunton",
    "gillespie": "Gillespie",
    "brighton": "Brighton",
    "bunker-hill": "Bunker Hill",
    "mt-olive": "Mt. Olive",
}

MUNICIPALITY_COUNTY = {
    "arnold": "jefferson-county",
    "festus": "jefferson-county",
    "byrnes-mill": "jefferson-county",
    "pevely": "jefferson-county",
    "crystal-city": "jefferson-county",
    "de-soto": "jefferson-county",
    "hillsboro": "jefferson-county",
    "herculaneum": "jefferson-county",
    "edwardsville": "madison-county",
    "glen-carbon": "madison-county",
    "troy": "madison-county",
    "highland": "madison-county",
    "granite-city": "madison-county",
    "collinsville": "madison-county",
    "alton": "madison-county",
    "maryville": "madison-county",
    "wood-river": "madison-county",
    "bethalto": "madison-county",
    "belleville": "st-clair-county",
    "ofallon-il": "st-clair-county",
    "mascoutah": "st-clair-county",
    "lebanon": "st-clair-county",
    "fairview-heights": "st-clair-county",
    "swansea": "st-clair-county",
    "shiloh": "st-clair-county",
    "freeburg": "st-clair-county",
    "millstadt": "st-clair-county",
    "waterloo": "monroe-county",
    "columbia-il": "monroe-county",
    "valmeyer": "monroe-county",
    "jerseyville": "jersey-county",
    "grafton": "jersey-county",
    "carlinville": "macoupin-county",
    "staunton": "macoupin-county",
    "gillespie": "macoupin-county",
    "brighton": "macoupin-county",
    "bunker-hill": "macoupin-county",
    "mt-olive": "macoupin-county",
}

# Event org names and source-list entity names.
ORG_INDEX: dict[str, dict[str, str | None]] = {
    "St. Louis County Council": {
        "scope": "county",
        "school_district": None,
        "municipality": None,
        "county": "st-louis-county",
    },
    "St. Charles County Council": {
        "scope": "county",
        "school_district": None,
        "municipality": None,
        "county": "st-charles-county",
    },
    "Jefferson County Council": {
        "scope": "county",
        "school_district": None,
        "municipality": None,
        "county": "jefferson-county",
    },
    "Madison County Board": {
        "scope": "county",
        "school_district": None,
        "municipality": None,
        "county": "madison-county",
    },
    "St. Clair County Board": {
        "scope": "county",
        "school_district": None,
        "municipality": None,
        "county": "st-clair-county",
    },
    "Monroe County Board of Commissioners": {
        "scope": "county",
        "school_district": None,
        "municipality": None,
        "county": "monroe-county",
    },
    "Jersey County Board": {
        "scope": "county",
        "school_district": None,
        "municipality": None,
        "county": "jersey-county",
    },
    "Macoupin County Board": {
        "scope": "county",
        "school_district": None,
        "municipality": None,
        "county": "macoupin-county",
    },
}

DISTRICT_ORGS = {
    "Bayless School District": "bayless",
    "Brentwood School District": "brentwood",
    "City of St. Charles School District": "city-of-st-charles",
    "School District of Clayton": "clayton",
    "Francis Howell School District": "francis-howell",
    "Hancock Place School District": "hancock-place",
    "Kirkwood School District": "kirkwood",
    "Ladue School District": "ladue",
    "Lindbergh Schools": "lindbergh",
    "Mehlville School District": "mehlville",
    "Parkway School District": "parkway",
    "Rockwood School District": "rockwood",
    "School District of University City": "university-city",
    "Valley Park School District": "valley-park",
    "Webster Groves School District": "webster-groves",
    "Wentzville School District": "wentzville",
    "Special School District of St. Louis County (SSD)": "ssd",
    "Festus R-VI": "festus-r-vi",
    "Festus R-VI School District": "festus-r-vi",
    "Fox C-6": "fox-c-6",
    "Northwest R-I": "northwest-r-i",
    "Dunklin R-V": "dunklin-r-v",
    "Hillsboro R-III": "hillsboro-r-iii",
    "Windsor C-1": "windsor-c-1",
    "De Soto 73": "de-soto-73",
    "Grandview R-II": "grandview-r-ii",
    "Jefferson County R-VII": "jefferson-county-r-vii",
    "Crystal City 47": "crystal-city-47",
    "Triad CUSD 2": "triad-cusd-2",
    "Collinsville CUSD 10": "collinsville-cusd-10",
    "Bethalto CUSD 8": "bethalto-cusd-8",
    "Edwardsville CUSD 7": "edwardsville-cusd-7",
    "Granite City CUSD 9": "granite-city-cusd-9",
    "Alton CUSD 11": "alton-cusd-11",
    "Roxana CUSD 1": "roxana-cusd-1",
    "Highland CUSD 5": "highland-cusd-5",
    "O'Fallon Township HSD 203": "ofallon-thsd-203",
    "O'Fallon Township High School District 203": "ofallon-thsd-203",
    "Belleville Township HSD 201": "belleville-thsd-201",
    "Belleville Township High School District 201": "belleville-thsd-201",
    "Freeburg CHSD 77": "freeburg-chsd-77",
    "O'Fallon CCSD 90": "ofallon-ccsd-90",
    "Belleville SD 118": "belleville-sd-118",
    "Mascoutah CUSD 19": "mascoutah-cusd-19",
    "Freeburg CCSD 70": "freeburg-ccsd-70",
    "Shiloh Village SD 85": "shiloh-village-sd-85",
    "Millstadt CCSD 160": "millstadt-ccsd-160",
    "Central SD 104": "central-sd-104",
    "Wolf Branch SD 113": "wolf-branch-sd-113",
    "Lebanon CUSD 9": "lebanon-cusd-9",
    "Dupo CUSD 196": "dupo-cusd-196",
    "Waterloo CUSD 5": "waterloo-cusd-5",
    "Columbia CUSD 4": "columbia-cusd-4",
    "Valmeyer CUSD 3": "valmeyer-cusd-3",
    "Jersey CUSD 100": "jersey-cusd-100",
    "Carlinville CUSD 1": "carlinville-cusd-1",
    "Staunton CUSD 6": "staunton-cusd-6",
    "Gillespie CUSD 7": "gillespie-cusd-7",
    "Southwestern CUSD 9": "southwestern-cusd-9",
    "Bunker Hill CUSD 8": "bunker-hill-cusd-8",
    "Mt. Olive CUSD 5": "mt-olive-cusd-5",
    "North Mac CUSD 34": "north-mac-cusd-34",
}

MUNICIPALITY_ORGS = {
    "City of Arnold": "arnold",
    "City of Festus": "festus",
    "City of Byrnes Mill": "byrnes-mill",
    "City of Pevely": "pevely",
    "City of Crystal City": "crystal-city",
    "City of De Soto": "de-soto",
    "City of Hillsboro": "hillsboro",
    "City of Herculaneum": "herculaneum",
    "City of Edwardsville": "edwardsville",
    "Village of Glen Carbon": "glen-carbon",
    "City of Troy": "troy",
    "City of Highland": "highland",
    "City of Highland, IL": "highland",
    "City of Granite City": "granite-city",
    "City of Collinsville": "collinsville",
    "City of Alton": "alton",
    "Village of Maryville": "maryville",
    "City of Wood River": "wood-river",
    "Village of Bethalto": "bethalto",
    "City of Belleville": "belleville",
    "City of O'Fallon, IL": "ofallon-il",
    "City of Mascoutah": "mascoutah",
    "City of Lebanon, IL": "lebanon",
    "City of Fairview Heights": "fairview-heights",
    "Village of Swansea": "swansea",
    "Village of Shiloh": "shiloh",
    "Village of Freeburg": "freeburg",
    "Village of Millstadt": "millstadt",
    "City of Waterloo, IL": "waterloo",
    "City of Columbia, IL": "columbia-il",
    "Village of Valmeyer": "valmeyer",
    "City of Jerseyville": "jerseyville",
    "Village of Grafton": "grafton",
    "City/Village of Carlinville": "carlinville",
    "City/Village of Staunton": "staunton",
    "City/Village of Gillespie": "gillespie",
    "City/Village of Brighton": "brighton",
    "City/Village of Bunker Hill": "bunker-hill",
    "City/Village of Mt. Olive": "mt-olive",
}

METRO_ORGS = {
    "St. Louis Young Republicans",
    "Republican Party, City of St. Louis (City Central Committee)",
    "Missouri Right to Life – Eastern Region",
    "Federalist Society – St. Louis Lawyers Chapter",
    "Wild Horse Township Republican Club",
    "Republican Central Committee of St. Louis County",
    "St. Charles County Republican Central Committee",
    "Americans for Prosperity – Missouri (AFP-MO)",
    "Jefferson County Republican Club (MO)",
    "Jefferson County Republican Central Committee (MO)",
    "Jefferson County Pachyderm Club",
    "Madison County Republican Central Committee",
    "St. Clair County Republican Central Committee",
    "Monroe County Republican Central Committee",
    "Jersey County Republican Central Committee",
    "Jersey County Republican Central Committee / Jersey County Republicans",
    "Macoupin County Republican Central Committee",
}


def _normalize_org(org: str) -> str:
    return " ".join((org or "").replace("—", "–").split())


def county_slug_from_name(name: str | None) -> str | None:
    if not name:
        return None
    if name in COUNTIES:
        return name
    return COUNTY_NAME_TO_SLUG.get(name.strip())


def _district_meta(slug: str) -> dict[str, str | None]:
    return {
        "scope": "school_district",
        "school_district": slug,
        "municipality": None,
        "county": DISTRICT_COUNTY[slug],
    }


def _municipality_meta(slug: str) -> dict[str, str | None]:
    return {
        "scope": "city_council",
        "school_district": None,
        "municipality": slug,
        "county": MUNICIPALITY_COUNTY[slug],
    }


def map_org(org: str, category: str | None = None, county_name: str | None = None) -> dict[str, str | None]:
    """Return scope metadata for an organization name."""
    name = _normalize_org(org)
    if name in ORG_INDEX:
        return dict(ORG_INDEX[name])
    if name in DISTRICT_ORGS:
        return _district_meta(DISTRICT_ORGS[name])
    if name in MUNICIPALITY_ORGS:
        return _municipality_meta(MUNICIPALITY_ORGS[name])
    if name in METRO_ORGS or category == "conservative_org":
        county = county_slug_from_name(county_name) or "metro"
        return {
            "scope": "metro",
            "school_district": None,
            "municipality": None,
            "county": county if county != "metro" else "metro",
        }

    lowered = name.lower()
    if "special school district" in lowered or lowered.endswith("(ssd)"):
        return _district_meta("ssd")
    if "st. louis county council" in lowered or "st louis county council" in lowered:
        return dict(ORG_INDEX["St. Louis County Council"])
    if "st. charles county council" in lowered or "st charles county council" in lowered:
        return dict(ORG_INDEX["St. Charles County Council"])

    county = county_slug_from_name(county_name)
    if category == "county_board" and county:
        return {
            "scope": "county",
            "school_district": None,
            "municipality": None,
            "county": county,
        }
    if category == "city_council" and county:
        return {
            "scope": "city_council",
            "school_district": None,
            "municipality": None,
            "county": county,
        }
    if category == "school_district" and county:
        return {
            "scope": "school_district",
            "school_district": None,
            "municipality": None,
            "county": county,
        }

    for slug, label in SCHOOL_DISTRICTS.items():
        if label.lower() in lowered and ("school" in lowered or "district" in lowered or "cusd" in lowered):
            return _district_meta(slug)

    return {
        "scope": "metro",
        "school_district": None,
        "municipality": None,
        "county": "metro",
    }


def load_sources() -> list[dict]:
    if not SOURCES_PATH.exists():
        return []
    return json.loads(SOURCES_PATH.read_text(encoding="utf-8"))


def grouped_counties() -> list[dict]:
    groups = {"Missouri": [], "Illinois": []}
    for slug, name in COUNTIES.items():
        groups[COUNTY_STATE[slug]].append({"slug": slug, "name": name})
    return [{"state": state, "counties": items} for state, items in groups.items()]


def grouped_districts() -> list[dict]:
    groups: dict[str, list[dict]] = {slug: [] for slug in COUNTIES}
    for slug, name in SCHOOL_DISTRICTS.items():
        county = DISTRICT_COUNTY[slug]
        groups[county].append({"slug": slug, "name": name, "county": county})
    result = []
    for county, items in groups.items():
        if items:
            result.append(
                {
                    "county": county,
                    "county_name": COUNTIES[county],
                    "state": COUNTY_STATE[county],
                    "districts": items,
                }
            )
    return result


def grouped_municipalities() -> list[dict]:
    groups: dict[str, list[dict]] = {slug: [] for slug in COUNTIES}
    for slug, name in MUNICIPALITIES.items():
        county = MUNICIPALITY_COUNTY[slug]
        groups[county].append({"slug": slug, "name": name, "county": county})
    result = []
    for county, items in groups.items():
        if items:
            result.append(
                {
                    "county": county,
                    "county_name": COUNTIES[county],
                    "state": COUNTY_STATE[county],
                    "municipalities": items,
                }
            )
    return result
