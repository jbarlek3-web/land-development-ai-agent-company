#!/usr/bin/env python3
"""
score_leads.py — Apply Pre-Listing Land Seller ID signal-stacking to raw parcel JSON.

Usage:
    python score_leads.py \
        --input /path/to/parcels.json \
        --field-map /path/to/field_map.json \
        --county "Isle of Wight" \
        --state VA \
        --output /path/to/leads.csv

Input:  JSON list of attribute dicts (output of fetch_parcels.py)
        field_map.json: canonical→county field name mapping (output of detect_fields.py)
Output: CSV with tier, signal_score, signals, and all normalized lead fields
"""
import argparse
import csv
import json
import sys
from datetime import datetime, timezone


# ── Signal scoring ─────────────────────────────────────────────────────────────

def score(attrs: dict, state: str) -> tuple[int, list[str]]:
    """Return (score, signals) for a single normalized parcel attribute dict."""
    pts = 0
    signals: list[str] = []

    # 1. Out-of-state owner
    mail_state = (attrs.get("mail_state") or "").strip().upper()
    if mail_state and mail_state != state.upper():
        pts += 1
        signals.append("out_of_state_owner")

    # 2. Absentee owner (mailing ≠ site)
    site = (attrs.get("site_address") or "").strip().upper()
    mail = (attrs.get("mail_address") or "").strip().upper()
    if mail and site and len(mail) > 5 and len(site) > 5:
        if mail[:10] not in site and site[:10] not in mail:
            pts += 1
            signals.append("absentee_owner")

    # 3. Long ownership (epoch ms from deed/sale date field)
    legal_start = attrs.get("legal_start")
    if legal_start:
        try:
            start_dt = datetime.fromtimestamp(int(legal_start) / 1000, tz=timezone.utc)
            years = (datetime.now(tz=timezone.utc) - start_dt).days / 365.25
            if years >= 20:
                pts += 2
                signals.append(f"long_ownership_{int(years)}yr")
            elif years >= 10:
                pts += 1
                signals.append(f"long_ownership_{int(years)}yr")
        except Exception:
            pass

    # 4. Vacant / unimproved
    class_desc = (attrs.get("class_desc") or "").strip().upper()
    prop_desc  = (attrs.get("prop_desc") or "").strip().upper()
    if "VACANT" in class_desc or "VACANT" in prop_desc or "UNIMPROVED" in class_desc:
        pts += 1
        signals.append("vacant_land")

    # 5. Low value per acre (< $1,000/ac)
    assessed = attrs.get("assessed_value") or 0
    acres    = attrs.get("acres") or 1
    if assessed > 0 and acres > 0:
        per_acre = assessed / acres
        if per_acre < 1000:
            pts += 1
            signals.append(f"low_value_per_acre_${int(per_acre)}")

    # 6. Multiple owners
    if (attrs.get("owner2") or "").strip():
        pts += 1
        signals.append("multiple_owners")

    # 7. Estate / trust / heirs
    owner1 = (attrs.get("owner1") or "").strip().upper()
    for kw in ["ESTATE", "HEIRS", "TRUSTEE", "TRUST", "ET AL", "ET UX", "EXECUTOR"]:
        if kw in owner1:
            pts += 1
            signals.append("estate_or_trust")
            break

    return pts, signals


def tier(score: int) -> int:
    if score >= 3:
        return 1
    if score == 2:
        return 2
    if score == 1:
        return 3
    return 4


# ── Normalization ──────────────────────────────────────────────────────────────

def normalize(raw: dict, field_map: dict[str, str]) -> dict:
    """Map raw county attributes → canonical attribute dict."""
    return {canonical: raw.get(county_field)
            for canonical, county_field in field_map.items()}


# ── Main ───────────────────────────────────────────────────────────────────────

FIELDNAMES = [
    "tier", "signal_score", "signals",
    "county", "state",
    "parcel_id", "property_address",
    "owner_name_1", "owner_name_2",
    "mailing_address", "mailing_city", "mailing_state", "mailing_zip",
    "acres", "land_class", "prop_desc", "zoning",
    "land_value", "assessed_value",
    "ownership_start_date", "ownership_years",
]


def build_row(attrs: dict, county: str, state: str) -> dict:
    pts, signals = score(attrs, state)

    # Ownership date / years
    legal_start = attrs.get("legal_start")
    ownership_date = ""
    ownership_years = ""
    if legal_start:
        try:
            start_dt = datetime.fromtimestamp(int(legal_start) / 1000, tz=timezone.utc)
            ownership_years = round((datetime.now(tz=timezone.utc) - start_dt).days / 365.25, 1)
            ownership_date  = start_dt.strftime("%Y-%m-%d")
        except Exception:
            pass

    return {
        "tier":               tier(pts),
        "signal_score":       pts,
        "signals":            "|".join(signals),
        "county":             county,
        "state":              state,
        "parcel_id":          (attrs.get("parcel_id") or "").strip(),
        "property_address":   (attrs.get("site_address") or "").strip(),
        "owner_name_1":       (attrs.get("owner1") or "").strip(),
        "owner_name_2":       (attrs.get("owner2") or "").strip(),
        "mailing_address":    (attrs.get("mail_address") or "").strip(),
        "mailing_city":       (attrs.get("mail_city") or "").strip(),
        "mailing_state":      (attrs.get("mail_state") or "").strip(),
        "mailing_zip":        (attrs.get("mail_zip") or "").strip(),
        "acres":              round(attrs.get("acres") or 0, 2),
        "land_class":         (attrs.get("class_desc") or "").strip(),
        "prop_desc":          (attrs.get("prop_desc") or "").strip(),
        "zoning":             (attrs.get("zoning") or "").strip(),
        "land_value":         attrs.get("land_value") or 0,
        "assessed_value":     attrs.get("assessed_value") or 0,
        "ownership_start_date": ownership_date,
        "ownership_years":    ownership_years,
    }


def main():
    parser = argparse.ArgumentParser(description="Score and tier parcel leads")
    parser.add_argument("--input",     required=True, help="Raw parcels JSON (from fetch_parcels.py)")
    parser.add_argument("--field-map", required=True, help="Field map JSON (from detect_fields.py)")
    parser.add_argument("--county",    required=True, help="County name (e.g. 'Isle of Wight')")
    parser.add_argument("--state",     required=True, help="State abbreviation (e.g. VA)")
    parser.add_argument("--output",    required=True, help="Output CSV path")
    args = parser.parse_args()

    with open(args.input, encoding="utf-8") as f:
        raw_records: list[dict] = json.load(f)

    with open(args.field_map, encoding="utf-8") as f:
        field_map: dict[str, str] = json.load(f)

    rows = []
    for raw in raw_records:
        attrs = normalize(raw, field_map)
        rows.append(build_row(attrs, args.county, args.state))

    # Sort: tier asc, score desc, ownership desc
    rows.sort(key=lambda r: (r["tier"], -r["signal_score"], -(r["ownership_years"] or 0)))

    with open(args.output, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDNAMES)
        writer.writeheader()
        writer.writerows(rows)

    # Summary
    tier_counts = {}
    for r in rows:
        tier_counts[r["tier"]] = tier_counts.get(r["tier"], 0) + 1

    print(f"Scored {len(rows)} parcels → {args.output}")
    for t in sorted(tier_counts):
        label = {1: "Tier 1 (Immediate)", 2: "Tier 2 (60-day)", 3: "Tier 3 (Quarterly)", 4: "Tier 4 (Awareness)"}
        print(f"  {label.get(t, f'Tier {t}')}: {tier_counts[t]}")


if __name__ == "__main__":
    main()
