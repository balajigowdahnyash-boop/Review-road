"""Session-local mapping for manually recorded public road damage."""
import pandas as pd
import streamlit as st
from mapping import ISSUES, PRIORITIES, make_issue, geojson_export
from inspection import safe_csv

st.set_page_config(page_title="Road Issue Map", layout="wide")
st.title("Road issue map")
st.caption("Manually record coordinates of public road damage. No automatic device GPS, live tracking or verified AI locations.")
st.info("Coordinates and labels are kept in this Streamlit session, not published to a shared database or sent to authorities. Do not enter home addresses, personal details or private locations.")
if "mapped_issues" not in st.session_state:
    st.session_state.mapped_issues = []

with st.form("map_issue"):
    road = st.text_input("Public road or segment label", max_chars=120)
    issue = st.selectbox("Issue type", ISSUES)
    priority = st.selectbox("Estimated priority", PRIORITIES)
    left, right = st.columns(2)
    lat = left.text_input("Latitude", placeholder="e.g. 12.97")
    lon = right.text_input("Longitude", placeholder="e.g. 77.59")
    submitted = st.form_submit_button("Add road issue")
    if submitted:
        try:
            row = make_issue(road, issue, priority, lat, lon)
            if len(st.session_state.mapped_issues) >= 500:
                raise ValueError("Session limit reached. Export and clear the current issues first.")
            st.session_state.mapped_issues.append(row)
            st.success("Road issue added to this session.")
        except ValueError as exc:
            st.error(str(exc))

rows = st.session_state.mapped_issues
if rows:
    priorities = st.multiselect("Filter by estimated priority", PRIORITIES, default=list(PRIORITIES))
    visible = [row for row in rows if row["Priority"] in priorities]
    a, b = st.columns(2)
    a.metric("Session issues", len(rows))
    b.metric("Matching issues", len(visible))
    if visible:
        frame = pd.DataFrame(visible)
        st.dataframe(frame, use_container_width=True, hide_index=True)
        if st.checkbox("Show geographic map", value=False,
                       help="The browser loads third-party basemap tiles, which may reveal the viewed geographic area."):
            colors = {"Low": "#32966a", "Medium": "#b88a16", "High": "#ea762c", "Critical": "#c72d40"}
            frame["Color"] = frame["Priority"].map(colors)
            st.map(frame, latitude="Latitude", longitude="Longitude", color="Color", size=12)
            st.caption("Green: Low · Yellow: Medium · Orange: High · Red: Critical. Priorities are manually entered.")
        st.download_button("Export matching issues as CSV",
                           safe_csv(visible, ["Road", "Issue", "Priority", "Latitude", "Longitude"]),
                           "mapped_issues.csv", "text/csv")
        st.download_button("Export matching issues as GeoJSON", geojson_export(visible),
                           "mapped_issues.geojson", "application/geo+json")
        st.caption("Exported coordinates may be sensitive; review before sharing.")
    else:
        st.info("No issues match these filters.")
    if st.button("Clear all mapped issues"):
        st.session_state.mapped_issues = []
        st.rerun()
else:
    st.info("Add a road issue to begin. No example coordinates are reported as real observations.")
