import requests
import sys
import json

def query_arcgis(lng, lat, service_url):
    params = {
        'geometry': f'{lng},{lat}',
        'geometryType': 'esriGeometryPoint',
        'spatialRel': 'esriSpatialRelIntersects',
        'units': 'esriSRUnit_Foot',
        'outFields': '*',
        'returnGeometry': 'true',
        'f': 'json',
        'inSR': '4326',
        'outSR': '4326'
    }
    
    try:
        response = requests.get(f"{service_url}/query", params=params)
        response.raise_for_status()
        return response.json()
    except Exception as e:
        return {"error": str(e)}

if __name__ == "__main__":
    if len(sys.argv) < 4:
        print(json.dumps({"error": "Usage: query_arcgis.py <lng> <lat> <service_url>"}))
        sys.exit(1)
        
    lng = sys.argv[1]
    lat = sys.argv[2]
    url = sys.argv[3]
    
    result = query_arcgis(lng, lat, url)
    print(json.dumps(result))
