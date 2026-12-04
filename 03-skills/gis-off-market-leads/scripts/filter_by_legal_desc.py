#!/usr/bin/env python3
"""
filter_by_legal_desc.py — Post-processing filter for scored lead CSVs.

Keeps only parcels whose legal description (prop_desc, with fallback to land_class)
contains subdivision-style keywords indicating platted lots, tracts, or blocks.
Deduplicates on parcel_id before writing output.

Usage:
    python filter_by_legal_desc.py \
        --input /path/to/leads.csv \
        --output /path/to/filtered_leads.csv

Optional flags:
    --county "Isle of Wight"   Filter to a single county (default: all counties)
    --tier 1                   Filter to a single tier (default: all tiers)
    --min-score 3              Minimum signal score (default: 0)
"""
import argparse
import csv
import re
import sys
from pathlib import Path


# ── Keyword rules ──────────────────────────────────────────────────────────────

# Patterns that must appear anywhere in the description (case-insensitive)
CONTAINS_PATTERNS: list[re.Pattern] = [
    re.compile(r'\bLots\b',   re.IGNORECASE),
    re.compile(r'\bLts\b',    re.IGNORECASE),
    re.compile(r'\bTracts\b', re.IGNORECASE),
    re.compile(r'\bTrs\b',    re.IGNORECASE),
    re.compile(r'\bBlocks\b', re.IGNORECASE),
    re.compile(r'\bBlks\b',   re.IGNORECASE),
    re.compile(r'\bAll\b',    re.IGNORECASE),
]

# Patterns that must appear at the START of the description (case-insensitive)
STARTS_PATTERNS: list[re.Pattern] = [
    re.compile(r'^Lots\s',    re.IGNORECASE),
    re.compile(r'^Lts\s',     re.IGNORECASE),
    re.compile(r'^Tracts\s',  re.IGNORECASE),
    re.compile(r'^Trs\s',     re.IGNORECASE),
    re.compile(r'^Blocks\s',  re.IGNORECASE),
    re.compile(r'^Blks\s',    re.IGNORECASE),
    re.compile(r'^All\s',     re.IGNORECASE),
]

ALL_PATTERNS: list[re.Pattern] = CONTAINS_PATTERNS + STARTS_PATTERNS


def matches_legal_desc(row: dict) -> bool:
    """
    Return True if the row's legal description matches any keyword rule.
    Checks prop_desc first; falls back to land_class if prop_desc is empty.
    """
    text = (row.get("prop_desc") or "").strip()
    if not text:
        text = (row.get("land_class") or "").strip()
    if not text:
        return False

    return any(pattern.search(text) for pattern in ALL_PATTERNS)


def load_csv(path: str) -> tuple[list[str], list[dict]]:
    """Return (fieldnames, rows) from a CSV file."""
    with open(path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        fieldnames = reader.fieldnames or []
        rows = list(reader)
    return list(fieldnames), rows


def write_csv(path: str, fieldnames: list[str], rows: list[dict]) -> None:
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)


def deduplicate(rows: list[dict]) -> list[dict]:
    """
    Remove duplicate rows by parcel_id + county composite key.
    Keeps the first occurrence (highest-scored, since input is pre-sorted).
    """
    seen: set[str] = set()
    unique: list[dict] = []
    for row in rows:
        key = f"{row.get('county', '')}|{row.get('parcel_id', '')}".strip("|")
        if key and key not in seen:
            seen.add(key)
            unique.append(row)
        elif not key:
            # No parcel_id — keep it, cannot deduplicate without a key
            unique.append(row)
    return unique


def apply_filters(rows: list[dict], county: str | None, tier: int | None, min_score: int) -> list[dict]:
    """Apply optional county, tier, and minimum score filters."""
    result = rows
    if county:
        result = [r for r in result if r.get("county", "").strip().lower() == county.strip().lower()]
    if tier is not None:
        result = [r for r in result if str(r.get("tier", "")).strip() == str(tier)]
    if min_score > 0:
        result = [r for r in result if int(r.get("signal_score") or 0) >= min_score]
    return result


def main() -> None:
    parser = argparse.ArgumentParser(
        description="Filter scored leads CSV by legal description keywords"
    )
    parser.add_argument("--input",     required=True, help="Scored leads CSV (from score_leads.py)")
    parser.add_argument("--output",    required=True, help="Output CSV path")
    parser.add_argument("--county",    default=None,  help="Restrict to one county (optional)")
    parser.add_argument("--tier",      type=int, default=None, help="Restrict to one tier (optional)")
    parser.add_argument("--min-score", type=int, default=0,    help="Minimum signal score (default: 0)")
    args = parser.parse_args()

    if not Path(args.input).exists():
        print(f"ERROR: Input file not found: {args.input}", file=sys.stderr)
        sys.exit(1)

    fieldnames, rows = load_csv(args.input)
    total_in = len(rows)

    # 1. Apply optional pre-filters
    rows = apply_filters(rows, args.county, args.tier, args.min_score)
    after_prefilter = len(rows)

    # 2. Legal description keyword filter
    rows = [r for r in rows if matches_legal_desc(r)]
    after_keyword = len(rows)

    # 3. Deduplicate on parcel_id + county
    rows = deduplicate(rows)
    after_dedup = len(rows)

    # 4. Write output
    Path(args.output).parent.mkdir(parents=True, exist_ok=True)
    write_csv(args.output, fieldnames, rows)

    # 5. Summary
    print(f"Input:          {total_in:,} rows")
    if args.county or args.tier or args.min_score:
        print(f"After filters:  {after_prefilter:,} rows")
    print(f"Keyword match:  {after_keyword:,} rows")
    print(f"After dedup:    {after_dedup:,} rows")
    print(f"Output:         {args.output}")

    if after_dedup == 0:
        print("\nWARNING: No rows matched. Check that prop_desc or land_class is populated "
              "in the input CSV. Run detect_fields.py to confirm field coverage.", file=sys.stderr)


if __name__ == "__main__":
    main()
