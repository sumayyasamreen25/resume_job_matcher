
from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle
)
from io import BytesIO


def generate_report(
    match_score,
    matched_skills,
    missing_skills,
    recommendations,
    learning_plan
):

    buffer = BytesIO()

    doc = SimpleDocTemplate(
        buffer,
        pagesize=A4
    )

    styles = getSampleStyleSheet()

    content = []

    content.append(
        Paragraph(
            "AI RESUME & JOB MATCHER",
            styles["Title"]
        )
    )

    content.append(Spacer(1, 15))

    content.append(
        Paragraph(
            "Resume Analysis Report",
            styles["Heading2"]
        )
    )

    content.append(Spacer(1, 10))

    content.append(
        Paragraph(
            f"Resume-Job Similarity: {match_score}%",
            styles["Heading2"]
        )
    )

    content.append(
        Paragraph("Matched Skills", styles["Heading2"])
    )

    content.append(
        Paragraph(
            ", ".join(matched_skills) if matched_skills else "None",
            styles["BodyText"]
        )
    )

    content.append(Spacer(1, 12))

    content.append(
        Paragraph("Missing Skills", styles["Heading2"])
    )

    content.append(
        Paragraph(
            ", ".join(missing_skills) if missing_skills else "None",
            styles["BodyText"]
        )
    )

    content.append(Spacer(1, 15))

    content.append(
        Paragraph("Recommended Job Roles", styles["Heading2"])
    )

    job_data = [["Job Role", "Skill Coverage"]]

    for job in recommendations:

        job_data.append([
            job["role"],
            f'{job["score"]}%'
        ])

    table = Table(job_data, colWidths=[300, 150])

    table.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.darkblue),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
        ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
        ("PADDING", (0, 0), (-1, -1), 8),
    ]))

    content.append(table)

    content.append(Spacer(1, 15))

    content.append(
        Paragraph(
            "Personalised Learning Recommendations",
            styles["Heading2"]
        )
    )

    for item in learning_plan:

        content.append(
            Paragraph(
                f'<b>{item["skill"].title()}</b>: '
                f'{item["suggestion"]}',
                styles["BodyText"]
            )
        )

        content.append(Spacer(1, 6))

    content.append(Spacer(1, 15))

    content.append(
        Paragraph(
            "Note: Matching scores are estimates and "
            "do not guarantee job selection.",
            styles["Italic"]
        )
    )

    doc.build(content)

    buffer.seek(0)

    return buffer.getvalue()
