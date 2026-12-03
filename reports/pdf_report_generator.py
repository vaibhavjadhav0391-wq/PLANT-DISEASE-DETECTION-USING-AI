"""
pdf_report_generator.py
-------------------------
Generates a downloadable PDF diagnosis report powered exclusively by
AgriSmart-AI India (DINOv2 ViT-B/14, 59 crops / 387 classes).
Includes:
1. Uploaded leaf image
2. Date and time
3. Prediction status (ACCEPTED / UNCERTAIN)
4. Predicted crop & disease
5. AgriSmart-AI softmax confidence
6. Top 5 alternative predictions
7. HSV image-based damage severity estimate (clearly separated from model confidence)
8. Optional real weather spread risk
9. Treatment advisory (included only when diagnosis is accepted/reliable)
"""

import os
from datetime import datetime
from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.lib import colors
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Image, Table, TableStyle, ListFlowable, ListItem
)
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle


def _bullet_list(items, styles):
    if not items:
        return Paragraph("-", styles["BodyText"])
    if isinstance(items, str):
        return Paragraph(items, styles["BodyText"])
    return ListFlowable(
        [ListItem(Paragraph(str(item), styles["BodyText"])) for item in items],
        bulletType="bullet",
        leftIndent=14,
    )


def _styled_table(rows, col_widths, header_bg="#FBF8F2"):
    tbl = Table(rows, colWidths=col_widths)
    tbl.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#E8DCC0")),
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor(header_bg)),
        ("FONTSIZE", (0, 0), (-1, -1), 9),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 5),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
    ]))
    return tbl


def generate_pdf_report(result, output_path):
    os.makedirs(os.path.dirname(output_path), exist_ok=True)

    doc = SimpleDocTemplate(
        output_path,
        pagesize=A4,
        topMargin=18 * mm,
        bottomMargin=18 * mm,
    )
    styles = getSampleStyleSheet()
    title_style = ParagraphStyle(
        "TitleStyle", parent=styles["Title"], textColor=colors.HexColor("#2C4C28")
    )
    heading_style = ParagraphStyle(
        "HeadingStyle", parent=styles["Heading2"], textColor=colors.HexColor("#3F6B3A")
    )
    muted_style = ParagraphStyle(
        "MutedStyle", parent=styles["BodyText"], textColor=colors.grey, fontSize=8.5
    )

    elements = []
    elements.append(Paragraph("AgriSmart-AI Plant Disease Diagnosis Report", title_style))
    timestamp_str = result.get("timestamp") or datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    elements.append(Paragraph(
        f"Generated: {timestamp_str} | Model: AgriSmart-AI India (DINOv2 ViT-B/14 · 59 Crops / 387 Classes)",
        muted_style,
    ))
    elements.append(Spacer(1, 10))

    # 1. Uploaded leaf image
    uploaded_path = result.get("_local_image_path")
    if uploaded_path and os.path.exists(uploaded_path):
        img = Image(uploaded_path, width=78 * mm, height=78 * mm, kind="proportional")
        img_table = Table([[img], [Paragraph("<b>Uploaded Leaf Image</b>", muted_style)]], colWidths=[165 * mm])
        img_table.setStyle(TableStyle([("ALIGN", (0, 0), (-1, -1), "CENTER")]))
        elements.append(img_table)
        elements.append(Spacer(1, 10))

    # 2. AgriSmart-AI Prediction Summary
    elements.append(Paragraph("Diagnosis Summary (AgriSmart-AI India)", heading_style))
    pred = result.get("prediction") or {}
    pred_status = str(result.get("prediction_status") or ("uncertain" if result.get("uncertain") else "accepted")).upper()
    crop_name = pred.get("plant", "-")
    disease_name = pred.get("disease", "-")
    disease_display = (
        f"{disease_name} (Uncertain — manual verification recommended)"
        if pred_status == "UNCERTAIN"
        else disease_name
    )

    data = [
        ["Field", "Result"],
        ["Prediction Status", pred_status],
        ["Predicted Crop", crop_name],
        ["Predicted Disease", disease_display],
        ["AgriSmart-AI Confidence", f'{pred.get("confidence", "-")}% (softmax probability, not guaranteed accuracy)'],
    ]
    if result.get("validation_message"):
        data.append(["Reliability Note", Paragraph(str(result["validation_message"]), styles["BodyText"])])

    elements.append(_styled_table(data, [50 * mm, 115 * mm]))
    elements.append(Spacer(1, 10))

    # 3. Top 5 Alternative Predictions
    top_k = pred.get("top_k") or []
    if top_k:
        elements.append(Paragraph("Top 5 Alternative Predictions", heading_style))
        top_rows = [["Rank", "Crop & Condition", "Confidence"]]
        for rank, entry in enumerate(top_k[:5], start=1):
            top_rows.append([
                str(rank),
                entry.get("display_name") or entry.get("class", "-"),
                f'{entry.get("confidence", "-")}%',
            ])
        elements.append(_styled_table(top_rows, [20 * mm, 108 * mm, 37 * mm]))
        elements.append(Spacer(1, 10))

    # 4. Damage Severity Estimate (HSV image processing, clearly separate from model confidence)
    severity = result.get("severity")
    if severity and "error" not in severity:
        elements.append(Paragraph("Damage Severity Estimate (HSV Image Processing)", heading_style))
        elements.append(Paragraph(
            f'{severity.get("severity_label")} — approx. '
            f'{severity.get("severity_percent")}% of detected leaf area shows discoloration '
            f'(estimated via HSV color thresholding, independent of AgriSmart-AI model confidence).',
            styles["BodyText"]
        ))
        elements.append(Spacer(1, 10))

    # 5. Real Weather Risk
    weather_risk = result.get("weather_risk")
    weather = result.get("weather")
    if weather_risk:
        elements.append(Paragraph("Weather Spread Risk", heading_style))
        weather_line = ""
        if weather:
            weather_line = (
                f'Observed weather: {weather.get("temperature_c")}°C, '
                f'{weather.get("humidity_percent")}% humidity ({weather.get("description")}). '
            )
        elements.append(Paragraph(
            f'{weather_line}Risk level: {weather_risk.get("risk_level")}. {weather_risk.get("note", "")}',
            styles["BodyText"]
        ))
        elements.append(Spacer(1, 10))

    # 6. Treatment Advisory (only when prediction is accepted/reliable)
    disease_info = result.get("disease_info")
    if pred_status == "ACCEPTED" and disease_info:
        elements.append(Paragraph("Treatment Advisory", heading_style))
        if "note" in disease_info:
            elements.append(Paragraph(disease_info["note"], styles["BodyText"]))
        else:
            for field, label in [("symptoms", "Symptoms"), ("treatment", "Recommended Management"), ("prevention", "Prevention")]:
                if field in disease_info:
                    elements.append(Paragraph(f"<b>{label}:</b>", styles["BodyText"]))
                    elements.append(_bullet_list(disease_info[field], styles))
                    elements.append(Spacer(1, 5))
    elif pred_status == "UNCERTAIN":
        elements.append(Paragraph("Treatment Advisory", heading_style))
        elements.append(Paragraph(
            "Treatment guidance is withheld because the AgriSmart-AI prediction status is UNCERTAIN. "
            "Capture a clearer close-up photo in good daylight or consult an agronomist before applying treatments.",
            styles["BodyText"]
        ))

    elements.append(Spacer(1, 14))
    elements.append(Paragraph(
        "AI LIMITATIONS & DISCLAIMER: Predictions are generated by AgriSmart-AI India (DINOv2 ViT-B/14) "
        "and HSV color-threshold severity estimation as decision support only. Confidence scores are softmax "
        "probabilities, not guaranteed diagnostic accuracy. Consult an agricultural expert before chemical treatment.",
        ParagraphStyle("Disclaimer", parent=styles["BodyText"], textColor=colors.grey, fontSize=8)
    ))

    doc.build(elements)
    return output_path
