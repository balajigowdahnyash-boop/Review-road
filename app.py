import streamlit as st
import pandas as pd
from survey import parse_survey
from inspection import estimate_repair, safe_csv
from pdf_report import make_pdf
from road_hero import show_road_hero

st.set_page_config(page_title="REVIVE ROAD", page_icon="🛣️", layout="wide")

st.title("🛣️ REVIVE ROAD")
st.subheader("ONE ROAD, MULTIPLE ROLES")
st.write("Road inspection and maintenance planning prototype")
show_road_hero()


data = {
    "Road": ["Road A", "Road B", "Road C", "Road D"],
    "Road Health": [85, 45, 92, 35],
    "Potholes": [1, 6, 0, 8],
    "Waterlogging": ["No", "Yes", "No", "Yes"],
    "Priority": ["Low", "High", "Low", "Critical"]
}

df = pd.DataFrame(data)
upload = st.file_uploader("Upload road survey CSV (optional, maximum 2 MB)", type=["csv"])
if upload is None:
    st.warning("Demo mode: These are sample values, not live road measurements.")
else:
    try:
        if upload.size > 2 * 1024 * 1024:
            raise ValueError("CSV must be 2 MB or smaller.")
        df = pd.DataFrame(parse_survey(upload.getvalue().decode("utf-8-sig")))
        st.info("Uploaded survey data: values are user-provided and not independently verified.")
    except (ValueError, UnicodeError) as exc:
        st.error(str(exc))
        st.stop()


col1, col2, col3 = st.columns(3)
col1.metric("Roads Monitored", len(df))
col2.metric("Average Road Health", f"{df['Road Health'].mean():.0f}/100")
col3.metric("Total Potholes", int(df["Potholes"].sum()))

st.subheader("Road Health Dashboard")
st.bar_chart(df.set_index("Road")["Road Health"])

st.subheader("Road Condition Details")
priorities = st.multiselect("Filter by maintenance priority", ["Low", "Medium", "High", "Critical"], default=["Low", "Medium", "High", "Critical"])
filtered = df[df["Priority"].isin(priorities)]
st.dataframe(filtered, use_container_width=True)
st.download_button("Download filtered survey CSV", safe_csv(filtered.to_dict("records"), list(df.columns)), "road_survey.csv", "text/csv")

st.subheader("Illustrative repair cost estimator")
st.caption("Manual measurements and editable example rates; not an official quotation or engineering assessment.")
left, right = st.columns(2)
area = left.number_input("Total measured damage area (m²)", 0.0, 100000.0, 2.0)
depth = left.number_input("Repair depth (m)", 0.001, 2.0, 0.05, format="%.3f")
rate = right.number_input("Material rate (INR/m³)", 0.0, 1000000.0, 12000.0)
count = right.number_input("Number of potholes", 0, 100000, 2)
labour = right.number_input("Labour per pothole (INR)", 0.0, 1000000.0, 1500.0)
estimate = estimate_repair(area, depth, rate, count, labour)
a, b, c = st.columns(3)
a.metric("Repair volume", f"{estimate['volume']:.3f} m³")
b.metric("Material cost", f"₹{estimate['material']:,.2f}")
c.metric("Total estimated cost", f"₹{estimate['total']:,.2f}")
st.caption(f"Labour cost: ₹{estimate['labour']:,.2f}. Excludes taxes, equipment and other site-specific costs.")

st.subheader("Report a Road Issue")
if "issue_reports" not in st.session_state:
    st.session_state.issue_reports = []
st.caption("Reports remain in this browser session only. Do not enter personal data.")
with st.form("report_form"):
    road = st.text_input("Road name")
    issue = st.selectbox(
        "Issue type",
        ["Pothole", "Cracked Road", "Waterlogging", "Damaged Road"]
    )
    details = st.text_area("Describe the issue")
    submitted = st.form_submit_button("Submit Report")

    if submitted:
        if road.strip() and details.strip():
            st.session_state.issue_reports.append({"Road": road.strip(), "Issue": issue, "Details": details.strip()})
            st.success(f"Session report recorded for {road}: {issue}")
            st.write(details)
            st.caption("This report is not permanently stored or sent to authorities.")
        else:
            st.error("Please enter the road name and issue description.")

if st.session_state.issue_reports:
    st.subheader("Session inspection reports")
    st.dataframe(pd.DataFrame(st.session_state.issue_reports), use_container_width=True)
    st.download_button("Export issue reports", safe_csv(st.session_state.issue_reports, ["Road", "Issue", "Details"]), "issue_reports.csv", "text/csv")
    st.download_button("Download inspection PDF", make_pdf(st.session_state.issue_reports), "inspection.pdf", "application/pdf")
    if st.button("Clear session reports"):
        st.session_state.issue_reports = []
        st.rerun()

st.caption("REVIVE ROAD | Road inspection prototype")
