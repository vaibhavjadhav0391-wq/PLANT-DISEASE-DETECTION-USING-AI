"""
pdf_report_generator.py
-------------------------
Generates a downloadable PDF diagnosis report in English (en), Marathi (mr),
or Hindi (hi) powered by AgriVision AI (DINOv2 ViT-B/14, 59 crops / 387 classes).
For Devanagari languages (mr/hi), renders HTML via headless Chromium/Edge so
Devanagari matras and conjuncts render cleanly, falling back to ReportLab.
"""

from __future__ import annotations

import base64
from datetime import datetime
import html
import mimetypes
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import (
    Image,
    ListFlowable,
    ListItem,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
    Table,
    TableStyle,
)

from reports.translations import (
    PDF_STRINGS,
    normalize_lang,
    translate_crop,
    translate_risk_level,
    translate_severity,
    translate_weather_note,
)


def _find_headless_browser() -> str | None:
    candidates = [
        r"C:\Program Files\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Google\Chrome\Application\chrome.exe",
        r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
        r"C:\Program Files\Microsoft\Edge\Application\msedge.exe",
        shutil.which("google-chrome"),
        shutil.which("chromium"),
        shutil.which("chromium-browser"),
        shutil.which("msedge"),
    ]
    for path in candidates:
        if path and os.path.exists(path):
            return path
    return None


def _image_to_data_uri(image_path: str | None) -> str | None:
    if not image_path or not os.path.exists(image_path):
        return None
    mime, _ = mimetypes.guess_type(image_path)
    mime = mime or "image/jpeg"
    data = Path(image_path).read_bytes()
    return f"data:{mime};base64,{base64.b64encode(data).decode('ascii')}"


def _html_list_block(items) -> str:
    if not items:
        return "<p>-</p>"
    if isinstance(items, str):
        return f"<p>{html.escape(items)}</p>"
    lis = "".join(f"<li>{html.escape(str(item))}</li>" for item in items)
    return f"<ul>{lis}</ul>"


def _build_localized_html(result: dict, lang: str) -> str:
    t = PDF_STRINGS[lang]
    pred = result.get("prediction") or {}
    pred_status_raw = str(
        result.get("prediction_status")
        or ("uncertain" if result.get("uncertain") else "accepted")
    ).upper()
    is_accepted = pred_status_raw == "ACCEPTED"
    status_display = t["status_accepted"] if is_accepted else t["status_uncertain"]

    crop_display = translate_crop(pred.get("plant"), lang)
    disease_raw = pred.get("disease") or "-"
    disease_display = (
        f"{disease_raw} {t['uncertain_suffix']}"
        if not is_accepted
        else str(disease_raw)
    )
    timestamp_str = result.get("timestamp") or datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    img_uri = _image_to_data_uri(result.get("_local_image_path"))
    img_block = (
        f"""
        <div class="img-wrap">
          <img src="{img_uri}" alt="{html.escape(t['uploaded_leaf_image'])}" />
          <div class="img-caption">{html.escape(t['uploaded_leaf_image'])}</div>
        </div>
        """
        if img_uri
        else ""
    )

    reliability_row = ""
    if result.get("validation_message"):
        reliability_row = f"""
        <tr>
          <td class="label">{html.escape(t['reliability_note'])}</td>
          <td>{html.escape(str(result['validation_message']))}</td>
        </tr>
        """

    top_k = pred.get("top_k") or []
    top_k_html = ""
    if top_k:
        rows_html = ""
        for rank, entry in enumerate(top_k[:5], start=1):
            label = entry.get("display_name") or entry.get("class", "-")
            conf = entry.get("confidence", "-")
            rows_html += f"""
            <tr>
              <td style="width:45px;text-align:center;">{rank}</td>
              <td>{html.escape(str(label))}</td>
              <td style="width:95px;text-align:right;font-weight:700;">{html.escape(str(conf))}%</td>
            </tr>
            """
        top_k_html = f"""
        <h2>{html.escape(t['top_5_heading'])}</h2>
        <table>
          <thead>
            <tr>
              <th style="width:45px;text-align:center;">{html.escape(t['rank_col'])}</th>
              <th>{html.escape(t['condition_col'])}</th>
              <th style="width:95px;text-align:right;">{html.escape(t['confidence_col'])}</th>
            </tr>
          </thead>
          <tbody>{rows_html}</tbody>
        </table>
        """

    severity = result.get("severity")
    severity_html = ""
    if severity and "error" not in severity:
        raw_label = severity.get("severity_label") or severity.get("severity_category") or "-"
        sev_label = translate_severity(raw_label, lang)
        sev_pct = severity.get("severity_percent")
        if sev_pct is None:
            sev_pct = severity.get("affected_percent", "-")
        severity_html = f"""
        <h2>{html.escape(t['severity_heading'])}</h2>
        <div class="info-box">
          {html.escape(t['severity_body'].format(label=sev_label, pct=sev_pct))}
        </div>
        """

    weather_risk = result.get("weather_risk")
    weather = result.get("weather")
    weather_html = ""
    if weather_risk:
        w_line = ""
        if weather:
            w_line = t["weather_observed"].format(
                temp=weather.get("temperature_c", "-"),
                humidity=weather.get("humidity_percent", "-"),
                desc=weather.get("description", "-"),
            )
        lvl_raw = weather_risk.get("risk_level", "-")
        lvl_disp = translate_risk_level(lvl_raw, lang)
        note_disp = translate_weather_note(lvl_raw, weather_risk.get("note", ""), lang)
        risk_line = t["weather_risk_line"].format(level=lvl_disp, note=note_disp)
        weather_html = f"""
        <h2>{html.escape(t['weather_heading'])}</h2>
        <div class="info-box">
          {html.escape(w_line + risk_line)}
        </div>
        """

    disease_info = result.get("disease_info")
    advisory_html = ""
    if is_accepted and disease_info:
        if "note" in disease_info and not (
            disease_info.get("symptoms")
            or disease_info.get("treatment")
            or disease_info.get("prevention")
        ):
            fallback_note = t["kb_fallback_note"].format(
                display_name=pred.get("display_name") or f"{crop_display} - {disease_raw}"
            ) if lang != "en" else disease_info["note"]
            advisory_html = f"""
            <h2>{html.escape(t['advisory_heading'])}</h2>
            <div class="info-box">{html.escape(str(fallback_note))}</div>
            """
        else:
            parts = []
            if disease_info.get("symptoms"):
                parts.append(f"<h3>{html.escape(t['symptoms_label'])}</h3>{_html_list_block(disease_info['symptoms'])}")
            if disease_info.get("cause"):
                parts.append(f"<p><strong>{html.escape(t['cause_label'])}:</strong> {html.escape(str(disease_info['cause']))}</p>")
            if disease_info.get("treatment"):
                parts.append(f"<h3>{html.escape(t['treatment_label'])}</h3>{_html_list_block(disease_info['treatment'])}")
            if disease_info.get("pesticide"):
                parts.append(f"<p><strong>{html.escape(t['pesticide_label'])}:</strong> {html.escape(str(disease_info['pesticide']))}</p>")
            if disease_info.get("organic"):
                parts.append(f"<p><strong>{html.escape(t['organic_label'])}:</strong> {html.escape(str(disease_info['organic']))}</p>")
            if disease_info.get("prevention"):
                parts.append(f"<h3>{html.escape(t['prevention_label'])}</h3>{_html_list_block(disease_info['prevention'])}")
            if disease_info.get("fertilizer"):
                parts.append(f"<p><strong>{html.escape(t['fertilizer_label'])}:</strong> {html.escape(str(disease_info['fertilizer']))}</p>")
            if disease_info.get("watering"):
                parts.append(f"<p><strong>{html.escape(t['watering_label'])}:</strong> {html.escape(str(disease_info['watering']))}</p>")
            advisory_html = f"""
            <h2>{html.escape(t['advisory_heading'])}</h2>
            <div class="info-box">{''.join(parts)}</div>
            """
    elif not is_accepted:
        advisory_html = f"""
        <h2>{html.escape(t['advisory_heading'])}</h2>
        <div class="warn-box">{html.escape(t['withheld_msg'])}</div>
        """

    return f"""<!DOCTYPE html>
<html lang="{html.escape(lang)}">
<head>
  <meta charset="UTF-8" />
  <style>
    @page {{ size: A4; margin: 14mm 15mm; }}
    * {{ box-sizing: border-box; }}
    body {{
      font-family: "Nirmala UI", "Noto Sans Devanagari", "Segoe UI", Arial, sans-serif;
      color: #18231c;
      margin: 0;
      padding: 0;
      font-size: 12.5px;
      line-height: 1.55;
    }}
    .header {{
      background: linear-gradient(135deg, #123e27 0%, #1d643e 100%);
      color: #ffffff;
      padding: 15px 18px;
      border-radius: 9px;
      margin-bottom: 14px;
    }}
    .header h1 {{ margin: 0 0 4px 0; font-size: 18px; }}
    .header .meta {{ font-size: 11px; color: #d8efe1; }}
    .img-wrap {{
      text-align: center;
      margin: 10px 0 14px 0;
      padding: 8px;
      border: 1px solid #d5e5db;
      border-radius: 8px;
      background: #f9fcfa;
    }}
    .img-wrap img {{
      max-width: 240px;
      max-height: 190px;
      object-fit: contain;
      border-radius: 6px;
    }}
    .img-caption {{ font-size: 11px; color: #4b6154; margin-top: 4px; font-weight: 600; }}
    h2 {{
      font-size: 14px;
      color: #154d30;
      margin: 14px 0 6px 0;
      border-bottom: 1.5px solid #d6e6dc;
      padding-bottom: 3px;
    }}
    h3 {{ font-size: 12.5px; color: #1d5e3b; margin: 7px 0 3px 0; }}
    table {{
      width: 100%;
      border-collapse: collapse;
      margin-bottom: 10px;
      font-size: 12px;
    }}
    th, td {{
      border: 1px solid #cfe0d5;
      padding: 6px 9px;
      text-align: left;
      vertical-align: top;
    }}
    th {{
      background-color: #eef6f1;
      color: #13452b;
      font-weight: 700;
    }}
    td.label {{
      width: 34%;
      font-weight: 700;
      background-color: #f7fbf8;
      color: #1b432e;
    }}
    .info-box {{
      background: #f6fbf8;
      border: 1px solid #d4e4da;
      border-radius: 7px;
      padding: 9px 12px;
      margin-bottom: 8px;
    }}
    .warn-box {{
      background: #fff9eb;
      border: 1px solid #f2cf7e;
      border-radius: 7px;
      padding: 9px 12px;
      margin-bottom: 8px;
    }}
    ul {{ margin: 3px 0 6px 0; padding-left: 18px; }}
    li {{ margin-bottom: 2px; }}
    p {{ margin: 3px 0; }}
    .disclaimer {{
      margin-top: 14px;
      padding-top: 8px;
      border-top: 1px solid #dce8e0;
      font-size: 10.5px;
      color: #55685d;
    }}
  </style>
</head>
<body>
  <div class="header">
    <h1>{html.escape(t['report_title'])}</h1>
    <div class="meta">{html.escape(t['generated_prefix'])}: {html.escape(str(timestamp_str))} | {html.escape(t['model_label'])}</div>
  </div>

  {img_block}

  <h2>{html.escape(t['diagnosis_summary'])}</h2>
  <table>
    <thead>
      <tr>
        <th>{html.escape(t['field_col'])}</th>
        <th>{html.escape(t['result_col'])}</th>
      </tr>
    </thead>
    <tbody>
      <tr>
        <td class="label">{html.escape(t['prediction_status'])}</td>
        <td><strong>{html.escape(status_display)}</strong></td>
      </tr>
      <tr>
        <td class="label">{html.escape(t['predicted_crop'])}</td>
        <td>{html.escape(str(crop_display))}</td>
      </tr>
      <tr>
        <td class="label">{html.escape(t['predicted_disease'])}</td>
        <td><strong>{html.escape(disease_display)}</strong></td>
      </tr>
      <tr>
        <td class="label">{html.escape(t['model_confidence'])}</td>
        <td>{html.escape(str(pred.get('confidence', '-')))}% ({html.escape(t['confidence_note'])})</td>
      </tr>
      {reliability_row}
    </tbody>
  </table>

  {top_k_html}
  {severity_html}
  {weather_html}
  {advisory_html}

  <div class="disclaimer">
    {html.escape(t['disclaimer'])}
  </div>
</body>
</html>
"""


def _render_html_to_pdf_browser(html_content: str, output_path: str) -> bool:
    browser = _find_headless_browser()
    if not browser:
        return False

    abs_out = os.path.abspath(output_path)
    with tempfile.TemporaryDirectory() as tmp_dir:
        html_path = os.path.join(tmp_dir, "report.html")
        user_data_dir = os.path.join(tmp_dir, "chrome_profile")
        Path(html_path).write_text(html_content, encoding="utf-8")
        html_uri = Path(html_path).as_uri()
        cmd = [
            browser,
            "--headless=new",
            "--disable-gpu",
            "--no-sandbox",
            "--no-pdf-header-footer",
            f"--user-data-dir={user_data_dir}",
            f"--print-to-pdf={abs_out}",
            html_uri,
        ]
        subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=30)
        return os.path.exists(abs_out) and os.path.getsize(abs_out) > 0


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


def _generate_reportlab_en(result: dict, output_path: str) -> str:
    t = PDF_STRINGS["en"]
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
    elements.append(Paragraph(t["report_title"], title_style))
    timestamp_str = result.get("timestamp") or datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    elements.append(Paragraph(
        f"{t['generated_prefix']}: {timestamp_str} | {t['model_label']}",
        muted_style,
    ))
    elements.append(Spacer(1, 10))

    uploaded_path = result.get("_local_image_path")
    if uploaded_path and os.path.exists(uploaded_path):
        img = Image(uploaded_path, width=78 * mm, height=78 * mm, kind="proportional")
        img_table = Table([[img], [Paragraph(f"<b>{t['uploaded_leaf_image']}</b>", muted_style)]], colWidths=[165 * mm])
        img_table.setStyle(TableStyle([("ALIGN", (0, 0), (-1, -1), "CENTER")]))
        elements.append(img_table)
        elements.append(Spacer(1, 10))

    elements.append(Paragraph(t["diagnosis_summary"], heading_style))
    pred = result.get("prediction") or {}
    pred_status = str(result.get("prediction_status") or ("uncertain" if result.get("uncertain") else "accepted")).upper()
    crop_name = pred.get("plant", "-")
    disease_name = pred.get("disease", "-")
    disease_display = (
        f"{disease_name} {t['uncertain_suffix']}"
        if pred_status == "UNCERTAIN"
        else disease_name
    )

    data = [
        [t["field_col"], t["result_col"]],
        [t["prediction_status"], pred_status],
        [t["predicted_crop"], crop_name],
        [t["predicted_disease"], disease_display],
        [t["model_confidence"], f'{pred.get("confidence", "-")}% ({t["confidence_note"]})'],
    ]
    if result.get("validation_message"):
        data.append([t["reliability_note"], Paragraph(str(result["validation_message"]), styles["BodyText"])])

    elements.append(_styled_table(data, [50 * mm, 115 * mm]))
    elements.append(Spacer(1, 10))

    top_k = pred.get("top_k") or []
    if top_k:
        elements.append(Paragraph(t["top_5_heading"], heading_style))
        top_rows = [[t["rank_col"], t["condition_col"], t["confidence_col"]]]
        for rank, entry in enumerate(top_k[:5], start=1):
            top_rows.append([
                str(rank),
                entry.get("display_name") or entry.get("class", "-"),
                f'{entry.get("confidence", "-")}%',
            ])
        elements.append(_styled_table(top_rows, [20 * mm, 108 * mm, 37 * mm]))
        elements.append(Spacer(1, 10))

    severity = result.get("severity")
    if severity and "error" not in severity:
        elements.append(Paragraph(t["severity_heading"], heading_style))
        elements.append(Paragraph(
            t["severity_body"].format(
                label=severity.get("severity_label"),
                pct=severity.get("severity_percent"),
            ),
            styles["BodyText"],
        ))
        elements.append(Spacer(1, 10))

    weather_risk = result.get("weather_risk")
    weather = result.get("weather")
    if weather_risk:
        elements.append(Paragraph(t["weather_heading"], heading_style))
        weather_line = ""
        if weather:
            weather_line = t["weather_observed"].format(
                temp=weather.get("temperature_c"),
                humidity=weather.get("humidity_percent"),
                desc=weather.get("description"),
            )
        elements.append(Paragraph(
            weather_line + t["weather_risk_line"].format(
                level=weather_risk.get("risk_level"),
                note=weather_risk.get("note", ""),
            ),
            styles["BodyText"],
        ))
        elements.append(Spacer(1, 10))

    disease_info = result.get("disease_info")
    if pred_status == "ACCEPTED" and disease_info:
        elements.append(Paragraph(t["advisory_heading"], heading_style))
        if "note" in disease_info and not (
            disease_info.get("symptoms")
            or disease_info.get("treatment")
            or disease_info.get("prevention")
        ):
            elements.append(Paragraph(disease_info["note"], styles["BodyText"]))
        else:
            for field, label in [
                ("symptoms", t["symptoms_label"]),
                ("treatment", t["treatment_label"]),
                ("prevention", t["prevention_label"]),
            ]:
                if field in disease_info:
                    elements.append(Paragraph(f"<b>{label}:</b>", styles["BodyText"]))
                    elements.append(_bullet_list(disease_info[field], styles))
                    elements.append(Spacer(1, 5))
    elif pred_status == "UNCERTAIN":
        elements.append(Paragraph(t["advisory_heading"], heading_style))
        elements.append(Paragraph(t["withheld_msg"], styles["BodyText"]))

    elements.append(Spacer(1, 14))
    elements.append(Paragraph(
        t["disclaimer"],
        ParagraphStyle("Disclaimer", parent=styles["BodyText"], textColor=colors.grey, fontSize=8),
    ))

    doc.build(elements)
    return output_path


def generate_pdf_report(result: dict, output_path: str, lang: str | None = None) -> str:
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    target_lang = normalize_lang(lang or result.get("language"))

    if target_lang in {"mr", "hi"}:
        html_doc = _build_localized_html(result, target_lang)
        if _render_html_to_pdf_browser(html_doc, output_path):
            return output_path

    return _generate_reportlab_en(result, output_path)
