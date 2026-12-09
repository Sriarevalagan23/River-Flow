"""PDF report generation."""
from io import BytesIO
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle


def build_pdf(title, summary_rows, survey_df=None, hydro_df=None):
    buffer = BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=A4, rightMargin=36, leftMargin=36)
    styles = getSampleStyleSheet()
    story = [Paragraph(title, styles["Title"]),
             Paragraph("RiverFlow numerical analysis report", styles["Normal"]),
             Spacer(1, 16),
             Paragraph("Summary of results", styles["Heading2"])]
    data = [["Parameter", "Value", "Unit"]] + summary_rows
    table = Table(data, hAlign="LEFT")
    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#12304A")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#B8C5D1")),
        ("PADDING", (0, 0), (-1, -1), 7),
        ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#F1F5F9")]),
    ]))
    story.append(table)
    if survey_df is not None:
        story += [Spacer(1, 18), Paragraph("Cross-section survey data", styles["Heading2"])]
        rows = [list(survey_df.columns)] + survey_df.round(4).astype(str).values.tolist()
        t = Table(rows, repeatRows=1)
        t.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#DCEAF4")),
            ("GRID", (0, 0), (-1, -1), 0.35, colors.grey),
            ("FONTSIZE", (0, 0), (-1, -1), 8),
            ("PADDING", (0, 0), (-1, -1), 4),
        ]))
        story.append(t)
    if hydro_df is not None:
        story += [Spacer(1, 18), Paragraph("Hydrograph data", styles["Heading2"])]
        rows = [list(hydro_df.columns)] + hydro_df.round(4).astype(str).values.tolist()
        t = Table(rows, repeatRows=1)
        t.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#DCEAF4")),
            ("GRID", (0, 0), (-1, -1), 0.35, colors.grey),
            ("FONTSIZE", (0, 0), (-1, -1), 8),
            ("PADDING", (0, 0), (-1, -1), 4),
        ]))
        story.append(t)
    story += [Spacer(1, 18),
              Paragraph("Note: Results depend on survey quality, station spacing, velocity representation and the assumptions selected. This tool is an educational estimation aid, not a certified flood-warning system.", styles["Italic"])]
    doc.build(story)
    buffer.seek(0)
    return buffer
