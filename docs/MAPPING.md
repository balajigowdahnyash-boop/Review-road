# Road issue mapping

Open Road Issue Map from the Streamlit page navigation. Enter a public road label, issue type, estimated priority and decimal latitude/longitude manually. Coordinates may be copied from a GPS receiver or a map, but they are not obtained or verified by this application. No automatic location permission is requested.

The session table and exports work without displaying a basemap. Enable Show geographic map if desired; the browser loads third-party basemap tiles, which may disclose the viewed geographic area. Pins represent user-entered observations and are colored by manually chosen priority.

Export matching records as CSV or GeoJSON (WGS84 longitude, latitude order). Exports are not submitted to authorities. The page holds at most 500 observations in Streamlit session state; they are not persistent records. Do not enter private locations or personal data and review exports before sharing.

This page does not attach coordinates to AI detections automatically, validate GPS accuracy, provide routing, or certify damage severity. Actual field validation and authenticated persistent storage remain future work.

Run synthetic coordinate and export tests with python -m unittest discover -s tests -v.
