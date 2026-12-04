#!/usr/bin/env python3
"""
detect_fields.py — Probe an ArcGIS FeatureServer layer and auto-map its fields
to the canonical schema used by score_leads.py.

Usage:
    python detect_fields.py --url <FeatureServer layer URL>

Outputs a JSON field-map to stdout:
    { "parcel_id": "PARCELID", "owner1": "OWNERNME1", ... }

Exit code 1 if the service is inaccessible or requires a token.
"""
import argparse
import json
import sys

import requests

# Canonical field → ordered list of candidate county field names (uppercase)
PATTERNS: dict[str, list[str]] = {
    "parcel_id":       ["PARCELID", "PARCEL_ID", "PIN", "APN", "GPIN", "MAPNO", "MAP_NO", "TAXID", "PARID"],
    "site_address":    ["SITEADDRESS", "SITE_ADDRESS", "PROPADDR", "PROP_ADDR", "ADDRESS", "SITUS", "SITUSADDR"],
    "owner1":          ["OWNERNME1", "OWNER1", "OWNERNAME", "OWNER_NAME", "GRANTEE", "OWNER", "OWNR_NAME"],
    "owner2":          ["OWNERNME2", "OWNER2", "COOWNER", "CO_OWNER"],
    "mail_address":    ["PSTLADDRESS", "MAIL_ADDR", "MAILADDR", "MAILINGADDRESS", "OWNER_ADDR", "MAIL_ADDRESS"],
    "mail_city":       ["PSTLCITY", "MAIL_CITY", "MAILCITY", "OWNER_CITY", "MAIL_CTY"],
    "mail_state":      ["PSTLSTATE", "MAIL_STATE", "MAILSTATE", "OWNER_STATE", "MAIL_ST"],
    "mail_zip":        ["PSTLZIP5", "MAIL_ZIP", "MAILZIP", "OWNER_ZIP", "ZIP", "MAIL_ZIP5"],
    "acres":           ["ACREAGE", "ACRES", "TOTALACRES", "TOTAL_ACRES", "CALCACRES", "STATEDAREA", "LANDAREA"],
    "class_desc":      ["CLASSDSCRP", "CLASS_DESC", "USEDSCRP", "USE_DESC", "LANDUSE", "LAND_USE", "PROPTYPE"],
    "legal_start":     ["LGLSTARTDT", "DEED_DATE", "SALE_DATE", "CONVDATE", "LASTDEEDDT", "DEEDDATE", "SALEDATE"],
    "land_value":      ["LNDVALUE", "LAND_VALUE", "LANDVAL", "LAND_VAL", "LAND_ASSD"],
    "assessed_value":  ["ASSESSEDVALUE", "ASSD_VAL", "TOTALVALUE", "TOTAL_VALUE", "CNTASSDVAL", "TOTAL_ASSD"],
    "zoning":          ["ZONING", "ZONE", "ZONECODE", "ZONE_CODE", "ZONEDSCRP"],
    "prop_desc":       ["PRPRTYDSCRP", "PROP_DESC", "DESCRIPTION", "PROPTYPE", "PROP_TYPE"],
}


def detect(layer_url: str) -> dict[str, str]:
    resp = requests.get(f"{layer_url}?f=json", timeout=15)
    data = resp.json()
    if "error" in data:
        raise RuntimeError(f"Service error: {data['error'].get('message')}")

    raw_fields = data.get("fields", [])
    if not raw_fields:
        raise RuntimeError("No fields returned — service may require authentication")

    # Build uppercase → original-case lookup
    upper_to_orig = {f["name"].upper(): f["name"] for f in raw_fields}

    field_map: dict[str, str] = {}
    for canonical, candidates in PATTERNS.items():
        for candidate in candidates:
            if candidate in upper_to_orig:
                field_map[canonical] = upper_to_orig[candidate]
                break

    return field_map


def main():
    parser = argparse.ArgumentParser(description="Auto-detect ArcGIS field mappings")
    parser.add_argument("--url", required=True, help="FeatureServer layer URL")
    args = parser.parse_args()

    try:
        field_map = detect(args.url)
    except Exception as e:
        print(f"ERROR: {e}", file=sys.stderr)
        sys.exit(1)

    print(json.dumps(field_map, indent=2))


if __name__ == "__main__":
    main()
