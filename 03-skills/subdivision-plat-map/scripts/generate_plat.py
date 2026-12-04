#!/usr/bin/env python3
import argparse
import json
import sys
import math
import numpy as np
import matplotlib.pyplot as plt
from pathlib import Path
from shapely.geometry import Polygon, LineString, Point, MultiPolygon
from shapely.ops import split, unary_union
from pyproj import Transformer

def geodetic_to_local(coords):
    """Convert WGS84 coordinates to a local planar system (UTM-like) for calculation."""
    # Use a simple transverse mercator centered on the first point
    lon0, lat0 = coords[0]
    # Rough approximation: 1 deg lat = 111km, 1 deg lon = 111km * cos(lat)
    lat_scale = 111320.0 * 3.28084 # meters to feet
    lon_scale = 111320.0 * math.cos(math.radians(lat0)) * 3.28084
    
    local_coords = []
    for lon, lat in coords:
        x = (lon - lon0) * lon_scale
        y = (lat - lat0) * lat_scale
        local_coords.append((x, y))
    return local_coords, (lon0, lat0, lon_scale, lat_scale)

def local_to_geodetic(x, y, context):
    lon0, lat0, lon_scale, lat_scale = context
    lon = x / lon_scale + lon0
    lat = y / lat_scale + lat0
    return lon, lat

class PlatGenerator:
    def __init__(self, boundary_coords, params):
        self.local_coords, self.geo_context = geodetic_to_local(boundary_coords)
        self.polygon = Polygon(self.local_coords)
        self.params = params
        self.lots = []
        self.roads = []

    def analyze_frontage(self):
        """Determine if existing frontage is sufficient."""
        # Simple logic: assume the first edge is the road frontage
        coords = list(self.polygon.exterior.coords)
        edge = LineString([coords[0], coords[1]])
        frontage_len = edge.length
        
        target_lots = self.params.get('target_lots', 1)
        min_frontage = self.params.get('min_frontage_ft', 50.0)
        
        if frontage_len < (target_lots * min_frontage):
            print(f"Insufficient frontage: {frontage_len:.1f}ft available, {target_lots * min_frontage:.1f}ft required.")
            return False
        return True

    def add_cul_de_sac(self):
        """Design a simple cul-de-sac road into the parcel."""
        # Logic: Start from the middle of the frontage edge and go inward
        coords = list(self.polygon.exterior.coords)
        p1, p2 = Point(coords[0]), Point(coords[1])
        start_point = Point((p1.x + p2.x)/2, (p1.y + p2.y)/2)
        
        # Go perpendicular to the frontage edge
        dx = p2.x - p1.x
        dy = p2.y - p1.y
        length = math.sqrt(dx**2 + dy**2)
        ux, uy = -dy/length, dx/length # Perpendicular unit vector
        
        # Check direction (inward)
        test_point = Point(start_point.x + ux*10, start_point.y + uy*10)
        if not self.polygon.contains(test_point):
            ux, uy = -ux, -uy
            
        # Road centerline
        road_len = min(300, self.polygon.area**0.5 * 0.5) # heuristic
        end_point = Point(start_point.x + ux*road_len, start_point.y + uy*road_len)
        
        # Create road ROW (50ft wide)
        row_width = self.params.get('road_right_of_way_ft', 50.0)
        road_line = LineString([start_point, end_point])
        road_row = road_line.buffer(row_width/2, cap_style=2) # flat cap
        
        # Add cul-de-sac bulb
        bulb_radius = self.params.get('cul_de_sac_radius_ft', 50.0)
        bulb = end_point.buffer(bulb_radius)
        
        self.road_geometry = unary_union([road_row, bulb])
        self.remaining_parcel = self.polygon.difference(self.road_geometry)
        self.roads.append(self.road_geometry)

    def subdivide(self):
        """Slice the parcel into lots."""
        if hasattr(self, 'remaining_parcel'):
            target = self.remaining_parcel
        else:
            target = self.polygon
            
        # Placeholder subdivision logic: recursive bisection
        def bisect(poly, count):
            if count <= 1:
                return [poly]
            # Simple horizontal/vertical split for demo
            minx, miny, maxx, maxy = poly.bounds
            if (maxx - minx) > (maxy - miny):
                line = LineString([( (minx+maxx)/2, miny-10), ((minx+maxx)/2, maxy+10)])
            else:
                line = LineString([(minx-10, (miny+maxy)/2), (maxx+10, (miny+maxy)/2)])
            
            result = split(poly, line)
            parts = list(result.geoms)
            if len(parts) < 2: return [poly]
            
            half = count // 2
            return bisect(parts[0], half) + bisect(parts[1], count - half)

        self.lots = bisect(target, self.params.get('target_lots', 1))

    def render(self, output_path):
        fig, ax = plt.subplots(figsize=(10, 10))
        
        # Draw Parent
        x, y = self.polygon.exterior.xy
        ax.plot(x, y, color='black', linewidth=2, label='Parent Parcel')
        
        # Draw Roads
        for road in self.roads:
            if isinstance(road, Polygon):
                x, y = road.exterior.xy
                ax.fill(x, y, color='lightgrey', alpha=0.5)
                ax.plot(x, y, color='grey', linestyle='--')
        
        # Draw Lots
        for i, lot in enumerate(self.lots):
            if isinstance(lot, Polygon):
                x, y = lot.exterior.xy
                ax.plot(x, y, color='blue', linewidth=1)
                # Label
                c = lot.centroid
                ax.text(c.x, c.y, f"Lot {i+1}\n{lot.area/43560:.2f} Ac", 
                        ha='center', va='center', fontsize=8)

        ax.set_aspect('equal')
        ax.set_title(f"Subdivision Plat: {self.params.get('parcel_id')}\nFOR EVALUATION PURPOSES ONLY")
        plt.savefig(output_path, dpi=300)
        plt.close()

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--input", required=True)
    parser.add_argument("--output", default="plat_map.png")
    parser.add_argument("--lots", type=int, default=5)
    parser.add_argument("--apn", default="Unknown")
    
    args = parser.parse_args()
    
    # Load input (expecting GeoJSON-like list of coords)
    with open(args.input, 'r') as f:
        data = json.load(f)
        # Handle different GeoJSON structures
        if 'features' in data:
            coords = data['features'][0]['geometry']['coordinates'][0]
        elif 'coordinates' in data:
            coords = data['coordinates'][0]
        else:
            coords = data

    params = {
        'target_lots': args.lots,
        'parcel_id': args.apn,
        'min_frontage_ft': 50.0,
        'road_right_of_way_ft': 50.0,
        'cul_de_sac_radius_ft': 50.0
    }
    
    gen = PlatGenerator(coords, params)
    if not gen.analyze_frontage():
        print("Adding road to provide required frontage...")
        gen.add_cul_de_sac()
    
    gen.subdivide()
    gen.render(args.output)
    print(f"Plat map generated: {args.output}")

if __name__ == "__main__":
    main()
