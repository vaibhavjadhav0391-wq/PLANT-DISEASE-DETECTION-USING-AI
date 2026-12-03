"""
pdf_report_generator.py
-------------------------
Generates a downloadable PDF report from a prediction result dict.
Includes: uploaded leaf image, Grad-CAM visualization, predicted crop and disease,
actual model softmax confidence, prediction status, top 3 differential predictions,
image-based damage severity estimate, optional real weather context, and timestamp.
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
    """Turns a Python list of strings (or single string) into a bulleted list."""
    if not items:
        return Paragraph("-", styles["BodyText"])
    if isinstance(items, str):
        return Paragraph(items, styles["BodyText"])
    return ListFlowable(
        [ListItem(Paragraph(str(item), styles["BodyText"])) for item in items],
        bulletType="bullet",
        leftIndent=14,
    )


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
        "MutedStyle", parent=styles["BodyText"], textColor=colors.grey, fontSize=9
    )

    elements = []

    elements.append(Paragraph("Plant Disease Diagnosis Report", title_style))
    timestamp_str = result.get("timestamp") or datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    elements.append(Paragraph(f"Generated: {timestamp_str}", muted_style))
    elements.append(Spacer(1, 10))

    # Uploaded leaf image & Grad-CAM visualization
    uploaded_path = result.get("_local_image_path")
    gradcam_path = (result.get("gradcam") or {}).get("heatmap_path")
    if not gradcam_path and result.get("gradcam_image"):
        gradcam_path = result.get("gradcam_image")

    img_row = []
    img_captions = []
    if uploaded_path and os.path.exists(uploaded_path):
        img_row.append(Image(uploaded_path, width=75 * mm, height=75 * mm, kind="proportional"))
        img_captions.append(Paragraph("<b>Uploaded Leaf Image</b>", muted_style))
    if gradcam_path and os.path.exists(gradcam_path):
        img_row.append(Image(gradcam_path, width=75 * mm, height=75 * mm, kind="proportional"))
        img_captions.append(Paragraph("<b>EfficientNet-B0 Grad-CAM Overlay</b>", muted_style))

    if img_row:
        img_table = Table([img_row, img_captions], colWidths=[80 * mm] * len(img_row))
        img_table.setStyle(TableStyle([
            ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("TOPPADDING", (0, 0), (-1, -1), 4),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
        ]))
        elements.append(img_table)
        elements.append(Spacer(1, 10))
    elif result.get("gradcam_error"):
        elements.append(Paragraph(f"Grad-CAM note: {result['gradcam_error']}", muted_style))
        elements.append(Spacer(1, 8))

    # Diagnosis summary
    elements.append(Paragraph("Model Prediction Summary (EfficientNet-B0)", heading_style))
    pred = result.get("prediction", {})
    pred_status = result.get("prediction_status") or (
        "uncertain" if result.get("uncertain") else "accepted"
    )
    crop_name = pred.get("plant", "-")
    disease_name = pred.get("disease", "-")
    if pred_status == "uncertain":
        disease_display = f"{disease_name} (Uncertain — retake recommended)"
    else:
        disease_display = disease_name

    data = [
        ["Prediction Status", pred_status.upper()],
        ["Predicted Crop", crop_name],
        ["Predicted Disease", disease_display],
        ["Model Confidence", f'{pred.get("confidence", "-")}% (softmax score, not guaranteed accuracy)'],
    ]
    if result.get("validation_message"):
        data.append(["Reliability Note", result["validation_message"]])

    table = Table(data, colWidths=[50 * mm, 115 * mm])
    table.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#E8DCC0")),
        ("BACKGROUND", (0, 0), (0, -1), colors.HexColor("#FBF8F2")),
        ("FONTSIZE", (0, 0), (-1, -1), 9.5),
        ("TOPPADDING", (0, 0), (-1, -1), 6),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
    ]))
    elements.append(table)
    elements.append(Spacer(1, 12))

    # Top 3 differential predictions
    top_k = pred.get("top_k") or []
    if top_k:
        elements.append(Paragraph("Top 3 Differential Predictions", heading_style))
        top_rows = [["Rank", "Class / Condition", "Model Confidence"]]
        for rank, entry in enumerate(top_k[:3], start=1):
            top_rows.append([
                str(rank),
                entry.get("display_name") or entry.get("class", "-"),
                f'{entry.get("confidence", "-")}%',
            ])
        top_table = Table(top_rows, colWidths=[20 * mm, 105 * mm, 40 * mm])
        top_table.setStyle(TableStyle([
            ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#E8DCC0")),
            ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#FBF8F2")),
            ("FONTSIZE", (0, 0), (-1, -1), 9.5),
            ("TOPPADDING", (0, 0), (-1, -1), 5),
            ("BOTTOMPADDING", (0, 0), (-1, -1), 5),
        ]))
        elements.append(top_table)
        elements.append(Spacer(1, 12))

    # Damage severity (clearly distinguished from EfficientNet-B0)
    severity = result.get("severity")
    if severity and "error" not in severity:
        elements.append(Paragraph("Damage Severity Estimate (Image Processing)", heading_style))
        elements.append(Paragraph(
            f'{severity.get("severity_label")} — approx. '
            f'{severity.get("severity_percent")}% of detected leaf area shows discoloration '
            f'(estimated via HSV color thresholding, independent of EfficientNet-B0).',
            styles["BodyText"]
        ))
        elements.append(Spacer(1, 12))

    # Real weather risk (only present when location + live weather succeeded)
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
        elements.append(Spacer(1, 12))

    # Knowledge base guidance
    disease_info = result.get("disease_info", {})
    if disease_info:
        elements.append(Paragraph("Agronomic Guidance", heading_style))
        if "note" in disease_info:
            elements.append(Paragraph(disease_info["note"], styles["BodyText"]))
        else:
            label_map = [
                ("symptoms", "Symptoms"),
                ("treatment", "Recommended Management"),
                ("prevention", "Prevention"),
            ]
            for field, label in label_map:
                if field in disease_info:
                    elements.append(Paragraph(f"<b>{label}:</b>", styles["BodyText"]))
                    elements.append(_bullet_list(disease_info[field], styles))
                    elements.append(Spacer(1, 6))

    elements.append(Spacer(1, 14))
    elements.append(Paragraph(
        "This report provides AI-assisted decision support using the AgriSmart-AI EfficientNet-B0 "
        "model and HSV image-based severity estimation. Confidence scores are softmax probabilities, "
        "not guaranteed accuracy, and do not replace advice from an agricultural expert.",
        ParagraphStyle("Disclaimer", parent=styles["BodyText"], textColor=colors.grey, fontSize=8)
    ))

    doc.build(elements)
    return output_path
