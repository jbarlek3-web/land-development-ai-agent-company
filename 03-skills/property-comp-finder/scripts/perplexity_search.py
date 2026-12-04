import os
import sys
import json
import argparse
import requests

def search_perplexity(query, mode="general", context=None):
    api_key = os.environ.get("SONAR_API_KEY")
    if not api_key:
        print(json.dumps({"error": "SONAR_API_KEY environment variable not set"}))
        sys.exit(1)

    url = "https://api.perplexity.ai/chat/completions"
    
    system_prompts = {
        "comps": "You are a real estate analyst. Find recent comparable sales data for the requested property type and location. Provide specific addresses, sale prices, dates, and property details. Always cite your sources.",
        "zoning": "You are an urban planner. Find recent zoning ordinance changes, SALDO updates, or municipal code amendments for the requested jurisdiction. Focus on recent news or council meeting notes. Always cite your sources.",
        "market": "You are a real estate economist. Find current market conditions including interest rates, supplied-model return rates, absorption rates, and construction costs for the requested area. Always cite your sources.",
        "planning": "You are a real estate developer. Find recent planning commission meetings, staff reports, and zoning hearings for the requested jurisdiction. Summarize key discussions that might affect development. Always cite your sources.",
        "general": "You are a real estate researcher. Provide accurate, up-to-date information based on the user's query. Always cite your sources."
    }
    
    system_prompt = system_prompts.get(mode, system_prompts["general"])
    
    if context:
        user_prompt = f"Context: {context}\n\nQuery: {query}"
    else:
        user_prompt = query

    payload = {
        "model": "sonar-pro",
        "messages": [
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_prompt}
        ]
    }
    
    headers = {
        "Authorization": f"Bearer {api_key}",
        "Content-Type": "application/json"
    }

    try:
        response = requests.post(url, json=payload, headers=headers)
        response.raise_for_status()
        data = response.json()
        
        result = {
            "query": query,
            "mode": mode,
            "response": data["choices"][0]["message"]["content"],
            "citations": data.get("citations", [])
        }
        return result
    except requests.exceptions.RequestException as e:
        return {"error": str(e)}

if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Search Perplexity Sonar API for real estate data")
    parser.add_argument("--query", required=True, help="Search query")
    parser.add_argument("--mode", choices=["comps", "zoning", "market", "planning", "general"], default="general", help="Search mode")
    parser.add_argument("--context", help="Optional context (e.g., county, state, property type)")
    
    args = parser.parse_args()
    
    result = search_perplexity(args.query, args.mode, args.context)
    print(json.dumps(result, indent=2))
