from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)


def _score_badge(score: float) -> tuple[str, colors.Color]:
    if score >= 0.85:
        return "Excellent", colors.HexColor("#1b5e20")
    if score >= 0.7:
        return "Good", colors.HexColor("#2e7d32")
    if score >= 0.5:
        return "Fair", colors.HexColor("#ef6c00")
    return "Needs Improvement", colors.HexColor("#b71c1c")


def _build_summary_table(report_data: dict) -> Table:
    overall_score = float(report_data["average_score"])
    rating, rating_color = _score_badge(overall_score)

    data = [
        ["Provider", report_data["provider"]],
        ["Model", report_data["model_name"]],
        ["Benchmarks Run", str(report_data["total_tests"])],
        ["Average Score", f"{overall_score:.2f}"],
        ["Rating", rating],
        ["Cached Results", str(report_data.get("cached_results", 0))],
        ["Fresh Results", str(report_data.get("fresh_results", 0))],
    ]

    table = Table(data, colWidths=[1.9 * inch, 4.0 * inch], hAlign="LEFT")
    style = [
        ("BACKGROUND", (0, 0), (-1, -1), colors.whitesmoke),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.lightgrey),
        ("PADDING", (0, 0), (-1, -1), 7),
        ("FONTNAME", (0, 0), (0, -1), "Helvetica-Bold"),
        ("TEXTCOLOR", (1, 4), (1, 4), rating_color),
    ]
    table.setStyle(TableStyle(style))
    return table


def _build_category_table(report_data: dict) -> Table:
    rows = [["Benchmark Type", "Count", "Average Score"]]
    for category, data in sorted(report_data["categories"].items()):
        rows.append([category.title(), str(data["count"]), f"{data['avg_score']:.2f}"])

    table = Table(rows, colWidths=[2.5 * inch, 1.2 * inch, 1.8 * inch], hAlign="LEFT")
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#12344d")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("BACKGROUND", (0, 1), (-1, -1), colors.HexColor("#f7fbff")),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#eef6fb")]),
                ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#b0bec5")),
                ("ALIGN", (1, 1), (-1, -1), "CENTER"),
                ("PADDING", (0, 0), (-1, -1), 7),
            ]
        )
    )
    return table


def _build_sample_results_table(results: list[dict]) -> Table:
    rows = [["Type", "Score", "Expected", "Response Preview"]]
    for item in results[:8]:
        expected = (item.get("expected") or "")[:40]
        response = (item.get("response") or "")[:70].replace("\n", " ")
        rows.append(
            [
                item["benchmark_type"].title(),
                f"{float(item['score']):.2f}",
                expected,
                response,
            ]
        )

    table = Table(
        rows,
        colWidths=[1.1 * inch, 0.8 * inch, 1.6 * inch, 3.0 * inch],
        hAlign="LEFT",
    )
    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#0d47a1")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("FONTNAME", (0, 0), (-1, 0), "Helvetica-Bold"),
                ("BACKGROUND", (0, 1), (-1, -1), colors.HexColor("#fafafa")),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, colors.HexColor("#f3f7fb")]),
                ("GRID", (0, 0), (-1, -1), 0.35, colors.HexColor("#cfd8dc")),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("PADDING", (0, 0), (-1, -1), 6),
            ]
        )
    )
    return table


def generate_pdf_report(filename: str, report_data: dict):
    doc = SimpleDocTemplate(
        filename,
        pagesize=A4,
        leftMargin=40,
        rightMargin=40,
        topMargin=40,
        bottomMargin=40,
    )
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        "ReportTitle",
        parent=styles["Title"],
        fontName="Helvetica-Bold",
        fontSize=22,
        textColor=colors.HexColor("#0b3954"),
        spaceAfter=10,
    )
    subtitle_style = ParagraphStyle(
        "ReportSubtitle",
        parent=styles["Normal"],
        fontSize=10,
        textColor=colors.HexColor("#546e7a"),
        spaceAfter=12,
    )
    section_style = ParagraphStyle(
        "SectionHeading",
        parent=styles["Heading2"],
        fontName="Helvetica-Bold",
        fontSize=14,
        textColor=colors.HexColor("#12344d"),
        spaceAfter=8,
    )
    note_style = ParagraphStyle(
        "ReportNote",
        parent=styles["Normal"],
        fontSize=9,
        textColor=colors.HexColor("#455a64"),
        leading=12,
    )

    elements = []
    elements.append(Paragraph("LLM Evaluation Scorecard", title_style))
    elements.append(
        Paragraph(
            "Automated benchmark report generated from factual QA, reasoning, code, and summarization tasks.",
            subtitle_style,
        )
    )
    elements.append(_build_summary_table(report_data))
    elements.append(Spacer(1, 16))

    elements.append(Paragraph("Category Performance", section_style))
    elements.append(_build_category_table(report_data))
    elements.append(Spacer(1, 16))

    elements.append(Paragraph("Sample Benchmark Outputs", section_style))
    elements.append(_build_sample_results_table(report_data.get("results", [])))
    elements.append(Spacer(1, 14))

    overall_score = float(report_data["average_score"])
    rating, _ = _score_badge(overall_score)
    elements.append(
        Paragraph(
            f"Overall interpretation: This model received a rating of <b>{rating}</b> with an average score of <b>{overall_score:.2f}</b> across {report_data['total_tests']} benchmark items.",
            note_style,
        )
    )

    doc.build(elements)
