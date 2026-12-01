"""Load and cache verified empirical datasets from data/*.csv for EP02-EP06 charts."""
import csv
import os

DATA_DIR = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "data")
_CACHE = {}


def _read_csv(filename: str):
    if filename not in _CACHE:
        path = os.path.join(DATA_DIR, filename)
        with open(path, "r", encoding="utf-8") as f:
            _CACHE[filename] = list(csv.DictReader(f))
    return _CACHE[filename]


def working_hours():
    rows = _read_csv("01_working_hours_huberman_minns_table3.csv")
    return [
        {
            "year": int(r["year"]),
            "us": int(r["us_annual_hours"]),
            "uk": int(r["uk_annual_hours"]),
            "fr": int(r["france_annual_hours"]),
            "de": int(r["germany_annual_hours"]),
            "old_w": int(r["old_world_weighted"]),
            "new_w": int(r["new_world_weighted"]),
        }
        for r in rows
    ]


def wage_hour_benchmarks():
    rows = _read_csv("02_conditional_wage_hour_benchmarks.csv")
    return [
        {
            "era": r["era"],
            "medium": r["medium"],
            "ticket": float(r["ticket_price_usd"]),
            "wage": r["hourly_mfg_wage_usd"],
            "low": float(r["work_hours_low"]),
            "mid": float(r["work_hours_mid"]),
            "high": float(r["work_hours_high"]),
        }
        for r in rows
    ]


def media_milestones():
    rows = _read_csv("03_media_institutional_milestones.csv")
    return [
        {
            "medium": r["medium"],
            "event_type": r["event_type"],
            "year": int(r["year"]),
            "label": r["event_label"],
            "institution": r["institution_or_context"],
        }
        for r in rows
    ]


def goetzmann_2011():
    rows = _read_csv("04_goetzmann_2011_econometrics.csv")
    return [
        {
            "section": r["section"],
            "model": r["model_or_test"],
            "var": r["variable"],
            "val": float(r["estimate_or_stat"]),
            "se": float(r["se_or_crit"]) if r["se_or_crit"] else None,
            "stars": r["sig_stars"],
            "period": r["sample_period"],
        }
        for r in rows
    ]


def nea_2008_sppa():
    rows = _read_csv("05_nea_2008_sppa_education.csv")
    return [
        {
            "level": r["education_level"],
            "adults_m": float(r["us_adults_millions"]),
            "any_pct": float(r["any_benchmark_pct"]),
            "museum_pct": float(r["art_museum_pct"]),
            "classical_pct": float(r["classical_music_pct"]),
            "opera_pct": float(r["opera_pct"]),
        }
        for r in rows
    ]


def streaming_concentration():
    rows = _read_csv("06_streaming_and_label_concentration.csv")
    return [
        {
            "dataset": r["dataset"],
            "category": r["category"],
            "share_pct": float(r["share_pct"]),
            "usd_b": float(r["usd_billions"]) if r["usd_billions"] else None,
        }
        for r in rows
    ]
