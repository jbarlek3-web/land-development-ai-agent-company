import math

def quadrant_bearing_to_azimuth(bearing_str):
    """
    Converts a quadrant bearing string (e.g., 'N 45-30-00 E') to a decimal azimuth in degrees.
    """
    parts = bearing_str.split()
    direction1 = parts[0].upper()
    angle_parts = parts[1].split('-')
    degrees = float(angle_parts[0])
    minutes = float(angle_parts[1])
    seconds = float(angle_parts[2])
    direction2 = parts[2].upper()

    decimal_degrees = degrees + (minutes / 60) + (seconds / 3600)

    if direction1 == 'N' and direction2 == 'E':
        azimuth = decimal_degrees
    elif direction1 == 'S' and direction2 == 'E':
        azimuth = 180 - decimal_degrees
    elif direction1 == 'S' and direction2 == 'W':
        azimuth = 180 + decimal_degrees
    elif direction1 == 'N' and direction2 == 'W':
        azimuth = 360 - decimal_degrees
    else:
        raise ValueError("Invalid bearing string format")

    return azimuth

def calculate_lat_dep(distance, azimuth_degrees):
    """
    Calculates latitude (Northing) and departure (Easting) from distance and azimuth.
    Azimuth should be in decimal degrees.
    """
    azimuth_radians = math.radians(azimuth_degrees)
    latitude = distance * math.cos(azimuth_radians)
    departure = distance * math.sin(azimuth_radians)
    return latitude, departure

def check_traverse_closure(courses):
    """
    Checks traverse closure and calculates misclosure.
    Courses is a list of tuples: [(distance, azimuth_degrees), ...]
    Returns (total_latitude, total_departure, linear_misclosure, precision_ratio)
    """
    total_latitude = 0.0
    total_departure = 0.0
    total_distance = 0.0

    for distance, azimuth_degrees in courses:
        lat, dep = calculate_lat_dep(distance, azimuth_degrees)
        total_latitude += lat
        total_departure += dep
        total_distance += distance

    linear_misclosure = math.sqrt(total_latitude**2 + total_departure**2)
    
    if total_distance > 0:
        precision_ratio = total_distance / linear_misclosure if linear_misclosure > 0 else float('inf')
    else:
        precision_ratio = float('inf') # No distance, perfect precision if no misclosure

    return total_latitude, total_departure, linear_misclosure, precision_ratio

def calculate_area_from_coordinates(coordinates):
    """
    Calculates the area of a polygon given a list of (easting, northing) coordinates.
    Uses the Shoelace formula.
    """
    n = len(coordinates)
    if n < 3:
        return 0.0

    area = 0.0
    for i in range(n):
        x1, y1 = coordinates[i]
        x2, y2 = coordinates[(i + 1) % n]
        area += (x1 * y2) - (x2 * y1)
    return abs(area / 2.0)

if __name__ == '__main__':
    # Example Usage
    print("--- Quadrant Bearing to Azimuth Test ---")
    print(f"N 45-30-00 E: {quadrant_bearing_to_azimuth('N 45-30-00 E'):.2f} degrees")
    print(f"S 45-30-00 E: {quadrant_bearing_to_azimuth('S 45-30-00 E'):.2f} degrees")
    print(f"S 45-30-00 W: {quadrant_bearing_to_azimuth('S 45-30-00 W'):.2f} degrees")
    print(f"N 45-30-00 W: {quadrant_bearing_to_azimuth('N 45-30-00 W'):.2f} degrees")

    print("\n--- Traverse Closure Test ---")
    # Example traverse (should close perfectly)
    test_courses_perfect = [
        (100, 0),    # North
        (100, 90),   # East
        (100, 180),  # South
        (100, 270)   # West
    ]
    lat, dep, misclosure, precision = check_traverse_closure(test_courses_perfect)
    print(f"Perfect Traverse: Lat={lat:.2f}, Dep={dep:.2f}, Misclosure={misclosure:.2f}, Precision=1:{precision:.0f}")

    # Example traverse (with some misclosure)
    test_courses_misclosure = [
        (100, 0),    # North
        (100, 90),   # East
        (100.1, 180),  # South slightly longer
        (100, 270.1)   # West slightly off angle
    ]
    lat, dep, misclosure, precision = check_traverse_closure(test_courses_misclosure)
    print(f"Misclosed Traverse: Lat={lat:.2f}, Dep={dep:.2f}, Misclosure={misclosure:.2f}, Precision=1:{precision:.0f}")

    print("\n--- Area Calculation Test ---")
    # Example coordinates for a square (10x10)
    square_coords = [
        (0, 0),
        (10, 0),
        (10, 10),
        (0, 10)
    ]
    area_square = calculate_area_from_coordinates(square_coords)
    print(f"Area of square: {area_square:.2f}")

    # Example coordinates for a triangle
    triangle_coords = [
        (0, 0),
        (5, 0),
        (0, 5)
    ]
    area_triangle = calculate_area_from_coordinates(triangle_coords)
    print(f"Area of triangle: {area_triangle:.2f}")
