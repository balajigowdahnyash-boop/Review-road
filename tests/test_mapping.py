import json
import unittest
from mapping import make_issue, geojson_export

class MappingTests(unittest.TestCase):
    def test_valid_coordinates(self):
        row = make_issue(" Road A ", "Pothole", "High", "12.97", "77.59")
        self.assertEqual(row["Road"], "Road A")
        self.assertEqual(row["Latitude"], 12.97)
        self.assertEqual(row["Longitude"], 77.59)

    def test_zero_and_boundaries(self):
        for lat, lon in [(0,0),(-90,-180),(90,180)]:
            row = make_issue("Road", "Pothole", "Low", lat, lon)
            self.assertEqual((row["Latitude"],row["Longitude"]), (lat,lon))

    def test_invalid_coordinates(self):
        for lat, lon in [(91,0),(0,181),("nan",0),(0,"inf"),("",0),(True,0)]:
            with self.subTest(lat=lat,lon=lon):
                with self.assertRaises(ValueError):
                    make_issue("Road", "Pothole", "Low", lat, lon)

    def test_invalid_metadata(self):
        for road, issue, priority in [("", "Pothole","High"),("Road","Unknown","High"),("Road","Pothole","Urgent")]:
            with self.assertRaises(ValueError):
                make_issue(road,issue,priority,0,0)

    def test_geojson_coordinate_order(self):
        row = make_issue("Road A","Pothole","Critical",12.97,77.59)
        result = json.loads(geojson_export([row]))
        self.assertEqual(result["type"],"FeatureCollection")
        self.assertEqual(result["features"][0]["geometry"]["coordinates"],[77.59,12.97])
        self.assertEqual(result["features"][0]["properties"]["Priority"],"Critical")
        self.assertEqual(json.loads(geojson_export([]))["features"],[])
