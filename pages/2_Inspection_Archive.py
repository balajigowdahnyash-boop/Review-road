import os
import streamlit as st
from storage import save_report, list_reports, delete_report
from pdf_report import make_pdf
from inspection import safe_csv

st.set_page_config(page_title="Inspection archive", layout="wide")
st.title("Local inspection archive")
path = os.getenv("ROAD_DB_PATH")
if not path:
    st.info("Persistent storage is disabled. For a private single-user installation, set ROAD_DB_PATH to a writable SQLite file and restart.")
    st.stop()
st.warning("Shared local database: anyone with access to this app can view or remove records. Do not enable on public hosting; no personal information.")
with st.form("archive"):
    road = st.text_input("Road name", max_chars=200)
    issue = st.selectbox("Issue", ["Pothole","Cracked Road","Waterlogging","Damaged Road"])
    details = st.text_area("Inspection notes", max_chars=4000)
    if st.form_submit_button("Save inspection"):
        try:
            save_report(path,road,issue,details)
            st.success("Saved locally.")
        except (ValueError,OSError) as exc:
            st.error(str(exc))
rows = list_reports(path)
if rows:
    st.dataframe(rows)
    st.download_button("Download archive CSV",safe_csv(rows,["id","created_at","road","issue","details"]),"archive.csv","text/csv")
    st.download_button("Download archive PDF",make_pdf(rows),"archive.pdf","application/pdf")
    selected = st.selectbox("Record ID to remove",[r["id"] for r in rows])
    if st.checkbox("Confirm permanent deletion") and st.button("Delete selected record"):
        delete_report(path,selected)
        st.rerun()
else:
    st.info("No saved inspections.")
