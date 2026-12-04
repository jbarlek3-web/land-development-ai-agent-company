#!/usr/bin/env python3
import json
import argparse
import sys
import os

def load_data():
    data_path = os.path.join(os.path.dirname(os.path.dirname(__file__)), 'references', '50_state_data.json')
    try:
        with open(data_path, 'r') as f:
            return json.load(f)
    except FileNotFoundError:
        print(f"Error: Data file not found at {data_path}")
        sys.exit(1)

def lookup_state(state_query, data):
    query = state_query.lower().strip()
    
    # Check exact matches first
    for record in data:
        if (record.get('State') or '').lower() == query or (record.get('Abbr') or '').lower() == query:
            return record
            
    # Check partial matches
    matches = []
    for record in data:
        if query in (record.get('State') or '').lower():
            matches.append(record)
            
    if len(matches) == 1:
        return matches[0]
    elif len(matches) > 1:
        print(f"Multiple matches found for '{state_query}':")
        for m in matches:
            print(f"  - {m.get('State')} ({m.get('Abbr')})")
        sys.exit(1)
        
    return None

def print_record(record, format_type='text'):
    if format_type == 'json':
        print(json.dumps(record, indent=2))
        return
        
    print(f"\n{'='*60}")
    print(f"  {record.get('State', 'Unknown')} ({record.get('Abbr', 'Unknown')}) - Development Reference")
    print(f"{'='*60}")
    
    print(f"\n[ OVERVIEW ]")
    print(f"Region: {record.get('Region', 'N/A')}")
    print(f"Counties: {record.get('# Counties', 'N/A')}")
    
    print(f"\n[ PLANNING & ZONING ]")
    print(f"Planning Law / Cite: {record.get('Planning Law / Cite', 'N/A')}")
    print(f"Subdivision Authority: {record.get('Subdivision Authority', 'N/A')}")
    print(f"State Planning Agency: {record.get('State Planning Agency', 'N/A')}")
    
    print(f"\n[ BUILDING CODES ]")
    print(f"Code Structure: {record.get('Building Code', 'N/A')}")
    print(f"Version/Type: {record.get('Code Version/Type', 'N/A')}")
    print(f"State Agency: {record.get('State Bldg Code Agency', 'N/A')}")
    
    print(f"\n[ ENVIRONMENTAL & STORMWATER ]")
    print(f"Stormwater Agency: {record.get('Stormwater Agency', 'N/A')}")
    print(f"NPDES Authority: {record.get('NPDES', 'N/A')}")
    print(f"Construction GP #: {record.get('Construction GP #', 'N/A')}")
    
    print(f"\n[ RESOURCES & NOTES ]")
    print(f"Municode URL: {record.get('Municode URL', 'N/A')}")
    print(f"Key Special Notes:\n  {record.get('Key Special Notes', 'N/A')}")
    print(f"{'='*60}\n")

def main():
    parser = argparse.ArgumentParser(description="Lookup municipality planning, zoning, and building code data by state.")
    parser.add_argument('state', help="State name or 2-letter abbreviation (e.g., 'Texas' or 'TX')")
    parser.add_argument('--json', action='store_true', help="Output in JSON format")
    
    args = parser.parse_args()
    
    data = load_data()
    record = lookup_state(args.state, data)
    
    if not record:
        print(f"Error: State '{args.state}' not found.")
        sys.exit(1)
        
    print_record(record, 'json' if args.json else 'text')

if __name__ == "__main__":
    main()
