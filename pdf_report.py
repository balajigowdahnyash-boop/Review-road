"""Generate a printable report of user-supplied inspection records."""
from io import BytesIO
from xml.sax.saxutils import escape

def make_pdf(rows):
    from reportlab.lib.styles import getSampleStyleSheet
    from reportlab.lib.pagesizes import A4
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
    buffer = BytesIO()
    styles = getSampleStyleSheet()
    story = [Paragraph("REVIVE ROAD - Inspection report", styles["Title"]),
             Paragraph("User-supplied records; not certified engineering assessments or reports to authorities.", styles["Normal"]), Spacer(1, 12)]
    for row in rows:
        story.append(Paragraph(escape(str(row.get("Road", row.get("road", "")))), styles["Heading2"]))
        for key, value in row.items():
            if key.lower() == "road":
                continue
            story.append(Paragraph(escape(str(key)) + ": " + escape(str(value)), styles["Normal"]))
        story.append(Spacer(1, 10))
    SimpleDocTemplate(buffer, pagesize=A4, title="Revive Road inspection report").build(story)
    return buffer.getvalue()
