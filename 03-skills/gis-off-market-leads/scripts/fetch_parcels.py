#!/usr/bin/env python3
"""
fetch_parcels.py — Pull parcels from a public ArcGIS FeatureServer REST endpoint.

Usage:
    python fetch_parcels.py \
        --url <FeatureServer layer URL> \
        --acres-field <field name> \
        --min-acres 5 \
        --max-acres 100 \
        --out-fields FIELD1,FIELD2,... \
        --output /path/to/output.json

Outputs a JSON file: list of attribute dicts, one per parcel.
Handles pagination automatically (1000 records/page).
"""
import argparse
import json
import time
import sys
from typing import Optional

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


def make_session() -> requests.Session:
    session = requests.Session()
    retry = Retry(total=3, backoff_factor=1, status_forcelist=[429, 500, 502, 503, 504])
    session.mount("https://", HTTPAdapter(max_retries=retry))
    session.mount("http://", HTTPAdapter(max_retries=retry))
    session.headers["User-Agent"] = "Mozilla/5.0 (GIS-Research)"
    return session


def probe_fields(layer_url: str, session: requests.Session) -> Optional[list[dict]]:
    """Return the layer's field list, or None if the service requires auth."""
    try:
        resp = session.get(f"{layer_url}?f=json", timeout=15)
        data = resp.json()
        if "error" in data:
            return None
        return data.get("fields", [])
    except Exception:
        return None


def fetch_all(
    layer_url: str,
    where: str,
    out_fields: list[str],
    session: requests.Session,
    batch: int = 1000,
) -> list[dict]:
    """Paginate through all matching features and return attribute dicts."""
    records = []
    offset = 0

    while True:
        params = {
            "where": where,
            "outFields": ",".join(out_fields),
            "f": "json",
            "resultRecordCount": batch,
            "resultOffset": offset,
            "returnGeometry": "false",
        }
        try:
            resp = session.get(f"{layer_url}/query", params=params, timeout=30)
            resp.raise_for_status()
            data = resp.json()
        except Exception as e:
            print(f"[fetch_parcels] ERROR at offset {offset}: {e}", file=sys.stderr)
            break

        if "error" in data:
            print(f"[fetch_parcels] SERVICE ERROR: {data['error'].get('message')}", file=sys.stderr)
            break

        features = data.get("features", [])
        if not features:
            break

        records.extend(f["attributes"] for f in features)
        print(f"[fetch_parcels] {len(records)} records...", file=sys.stderr)

        if not data.get("exceededTransferLimit", False):
            break

        offset += batch
        time.sleep(0.3)

    return records


def main():
    parser = argparse.ArgumentParser(description="Fetch parcels from ArcGIS FeatureServer")
    parser.add_argument("--url", required=True, help="FeatureServer layer URL (no /query)")
    parser.add_argument("--acres-field", required=True, help="Field name for acreage")
    parser.add_argument("--min-acres", type=float, default=5)
    parser.add_argument("--max-acres", type=float, default=100)
    parser.add_argument("--out-fields", default="*", help="Comma-separated field names, or *")
    parser.add_argument("--output", required=True, help="Output JSON file path")
    args = parser.parse_args()

    session = make_session()
    where = f"{args.acres_field} > {args.min_acres} AND {args.acres_field} < {args.max_acres}"
    out_fields = [f.strip() for f in args.out_fields.split(",")] if args.out_fields != "*" else ["*"]

    print(f"[fetch_parcels] Querying: {args.url}", file=sys.stderr)
    print(f"[fetch_parcels] WHERE: {where}", file=sys.stderr)

    records = fetch_all(args.url, where, out_fields, session)
    print(f"[fetch_parcels] Total: {len(records)} records", file=sys.stderr)

    with open(args.output, "w", encoding="utf-8") as f:
        json.dump(records, f, indent=2)
    print(f"[fetch_parcels] Written to {args.output}", file=sys.stderr)


if __name__ == "__main__":
    main()
