"""Validated, session-local road issue coordinates and GeoJSON export."""
import json
import math

ISSUES = ("Pothole", "Cracked Road", "Waterlogging", "Damaged Road")
PRIORITIES = ("Low", "Medium", "High", "Critical")


def make_issue(road, issue, priority, latitude, longitude):
    if not isinstance(road, str) or not road.strip() or len(road.strip()) > 120:
        raise ValueError("Enter a road label of 1–120 characters.")
    if issue not in ISSUES or priority not in PRIORITIES:
        raise ValueError("Invalid issue type or priority.")
    try:
        if isinstance(latitude, bool) or isinstance(longitude, bool):
            raise ValueError()
        lat, lon = float(latitude), float(longitude)
        if not math.isfinite(lat) or not math.isfinite(lon) or not -90 <= lat <= 90 or not -180 <= lon <= 180:
            raise ValueError()
    except (TypeError, ValueError, OverflowError):
        raise ValueError("Latitude must be -90 to 90 and longitude -180 to 180.") from None
    return {"Road": road.strip(), "Issue": issue, "Priority": priority,
            "Latitude": lat, "Longitude": lon}


def geojson_export(rows):
    features = []
    for row in rows:
        issue = make_issue(row["Road"], row["Issue"], row["Priority"],
                           row["Latitude"], row["Longitude"])
        features.append({
            "type": "Feature",
            "geometry": {"type": "Point", "coordinates": [issue["Longitude"], issue["Latitude"]]},
            "properties": {key: issue[key] for key in ("Road", "Issue", "Priority")}
        })
    return json.dumps({"type": "FeatureCollection", "features": features},
                      ensure_ascii=False, allow_nan=False, indent=2)
