
from pathlib import Path
import re

import markdown
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import inch
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image,
    Table,
    TableStyle,
    PageBreak
)
from bs4 import BeautifulSoup
from xml.sax.saxutils import escape

# Project paths
ROOT = Path(__file__).resolve().parent.parent
REPORT_FILE = ROOT / "reports" / "final_research_report.md"
OUTPUT_FILE = ROOT / "reports" / "data_science_research_report.pdf"

if not REPORT_FILE.exists():
    raise FileNotFoundError(f"Report not found: {REPORT_FILE}")

# Convert Markdown to HTML
markdown_text = REPORT_FILE.read_text(encoding="utf-8")
html = markdown.markdown(
    markdown_text,
    extensions=["tables", "fenced_code"]
)

soup = BeautifulSoup(html, "html.parser")

# PDF document
doc = SimpleDocTemplate(
    str(OUTPUT_FILE),
    pagesize=A4,
    rightMargin=0.65 * inch,
    leftMargin=0.65 * inch,
    topMargin=0.7 * inch,
    bottomMargin=0.7 * inch
)

styles = getSampleStyleSheet()

styles.add(ParagraphStyle(
    name="ReportTitle",
    parent=styles["Title"],
    alignment=TA_CENTER,
    fontSize=18,
    leading=23,
    spaceAfter=18
))

styles.add(ParagraphStyle(
    name="ReportHeading",
    parent=styles["Heading1"],
    fontSize=14,
    leading=18,
    spaceBefore=14,
    spaceAfter=8
))

styles.add(ParagraphStyle(
    name="ReportSubheading",
    parent=styles["Heading2"],
    fontSize=12,
    leading=15,
    spaceBefore=10,
    spaceAfter=6
))

story = []

def add_paragraph(text, style):
    text = re.sub(r"<(?!/?(?:b|i|u|strong|em|code)\b)[^>]*>", "", text)
    story.append(Paragraph(text, style))
    story.append(Spacer(1, 6))

# Process report elements
for element in soup.find_all(
    ["h1", "h2", "h3", "p", "ul", "ol", "table", "img", "pre"]
):
    if element.name in ["h1", "h2", "h3"]:
        text = escape(element.get_text(" ", strip=True))
        style = (
            styles["ReportTitle"] if element.name == "h1"
            else styles["ReportHeading"] if element.name == "h2"
            else styles["ReportSubheading"]
        )
        story.append(Paragraph(text, style))

    elif element.name == "p":
        if element.find("img"):
            continue
        text = escape(element.get_text(" ", strip=True))
        add_paragraph(text, styles["BodyText"])

    elif element.name in ["ul", "ol"]:
        for li in element.find_all("li", recursive=False):
            text = escape(li.get_text(" ", strip=True))
            story.append(Paragraph("• " + text, styles["BodyText"]))
            story.append(Spacer(1, 4))

    elif element.name == "img":
        image_path = (REPORT_FILE.parent / element.get("src", "")).resolve()
        if image_path.exists():
            img = Image(str(image_path))
            img._restrictSize(6.5 * inch, 5 * inch)
            story.append(img)
            caption = element.get("alt", "")
            if caption:
                story.append(Paragraph(escape(caption), styles["Italic"]))
            story.append(Spacer(1, 10))
        else:
            print("Missing image:", image_path)

    elif element.name == "table":
        rows = []
        for tr in element.find_all("tr"):
            cells = [
                Paragraph(escape(td.get_text(" ", strip=True)), styles["BodyText"])
                for td in tr.find_all(["th", "td"])
            ]
            rows.append(cells)

        if rows:
            table = Table(rows, repeatRows=1)
            table.setStyle(TableStyle([
                ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("FONTSIZE", (0, 0), (-1, -1), 8),
                ("LEFTPADDING", (0, 0), (-1, -1), 5),
                ("RIGHTPADDING", (0, 0), (-1, -1), 5),
            ]))
            story.append(table)
            story.append(Spacer(1, 12))

    elif element.name == "pre":
        text = escape(element.get_text())
        story.append(Paragraph(text.replace("\n", "<br/>"), styles["Code"]))
        story.append(Spacer(1, 8))

# Generate PDF
doc.build(story)

print("PDF generated successfully!")
print("PDF location:", OUTPUT_FILE)
