from io import BytesIO
from datetime import datetime
from xml.sax.saxutils import escape

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
    PageBreak
)


def generate_pdf_report(results):

    buffer = BytesIO()

    document = SimpleDocTemplate(
        buffer,
        pagesize=A4,
        rightMargin=45,
        leftMargin=45,
        topMargin=45,
        bottomMargin=45
    )

    styles = getSampleStyleSheet()

    title_style = ParagraphStyle(
        "ReportTitle",
        parent=styles["Title"],
        fontSize=22,
        alignment=TA_CENTER,
        textColor=colors.HexColor("#17365D"),
        spaceAfter=15
    )

    heading_style = ParagraphStyle(
        "SectionHeading",
        parent=styles["Heading2"],
        textColor=colors.HexColor("#17365D"),
        spaceBefore=15,
        spaceAfter=8
    )

    body_style = styles["BodyText"]

    story = []

    # Report title
    story.append(
        Paragraph("ECHO AI", title_style)
    )

    story.append(
        Paragraph(
            "Evidence-Based Claim Verification Report",
            ParagraphStyle(
                "Subtitle",
                parent=body_style,
                alignment=TA_CENTER
            )
        )
    )

    story.append(Spacer(1, 15))

    story.append(
        Paragraph(
            f"Generated: {datetime.now().strftime('%d %B %Y, %I:%M %p')}",
            body_style
        )
    )

    story.append(Spacer(1, 20))

    # Process each claim
    for index, item in enumerate(results, start=1):

        claim = item.get("claim", "Not available")

        verification = item.get("verification", {})

        evidence = item.get("evidence", [])

        verdict = verification.get(
            "verdict", "UNKNOWN"
        )

        confidence = verification.get(
            "confidence", 0
        )

        explanation = verification.get(
            "explanation", "No explanation available."
        )

        if isinstance(confidence, (int, float)):
            confidence_text = f"{confidence * 100:.1f}%"
        else:
            confidence_text = str(confidence)

        # Claim heading
        story.append(
            Paragraph(
                f"Claim {index}",
                heading_style
            )
        )

        story.append(
            Paragraph(
                f"<b>Claim:</b> {escape(str(claim))}",
                body_style
            )
        )

        story.append(Spacer(1, 8))

        # Verdict table
        table_data = [
            ["VERDICT", "CONFIDENCE"],
            [str(verdict), confidence_text]
        ]

        table = Table(
            table_data,
            colWidths=[240, 240]
        )

        table.setStyle(TableStyle([
            ("BACKGROUND", (0, 0), (-1, 0),
             colors.HexColor("#17365D")),
            ("TEXTCOLOR", (0, 0), (-1, 0),
             colors.white),
            ("BACKGROUND", (0, 1), (-1, 1),
             colors.HexColor("#EAF0F7")),
            ("GRID", (0, 0), (-1, -1), 0.5,
             colors.grey),
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("PADDING", (0, 0), (-1, -1), 8)
        ]))

        story.append(table)

        story.append(Spacer(1, 12))

        # Explanation
        story.append(
            Paragraph(
                "<b>Explanation:</b>",
                body_style
            )
        )

        story.append(
            Paragraph(
                escape(str(explanation)),
                body_style
            )
        )

        story.append(Spacer(1, 12))

        # Evidence
        story.append(
            Paragraph(
                "Retrieved Evidence",
                heading_style
            )
        )

        if not evidence:

            story.append(
                Paragraph(
                    "No evidence was retrieved.",
                    body_style
                )
            )

        for evidence_index, evidence_item in enumerate(
            evidence, start=1
        ):

            evidence_type = evidence_item.get(
                "evidence_type", "UNCLASSIFIED"
            )

            evidence_title = evidence_item.get(
                "title", "Untitled source"
            )

            evidence_content = evidence_item.get(
                "content", ""
            )

            evidence_url = evidence_item.get(
                "url", ""
            )

            story.append(
                Paragraph(
                    f"<b>Evidence {evidence_index}: "
                    f"{escape(str(evidence_type))}</b>",
                    body_style
                )
            )

            story.append(
                Paragraph(
                    escape(str(evidence_title)),
                    body_style
                )
            )

            story.append(
                Paragraph(
                    escape(str(evidence_content)),
                    body_style
                )
            )

            if evidence_url.startswith(("http://", "https://")):

                safe_url = escape(evidence_url, {'"': '&quot;'})

                story.append(
                    Paragraph(
                        f'<link href="{safe_url}" '
                        'color="blue">Open Source</link>',
                        body_style
                    )
                )

            story.append(Spacer(1, 10))

        story.append(Spacer(1, 15))

    # Footer
    def add_footer(canvas, doc):

        canvas.saveState()

        canvas.setFont("Helvetica", 8)

        canvas.setFillColor(colors.grey)

        canvas.drawString(
            45, 25,
            "Generated by ECHO AI"
        )

        canvas.drawRightString(
            A4[0] - 45,
            25,
            f"Page {doc.page}"
        )

        canvas.restoreState()

    document.build(
        story,
        onFirstPage=add_footer,
        onLaterPages=add_footer
    )

    buffer.seek(0)

    return buffer.getvalue()