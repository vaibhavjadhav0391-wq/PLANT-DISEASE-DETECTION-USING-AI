"""
backend/main.py
---------------
FastAPI backend integrating the pretrained AgriSmart-AI EfficientNet-B0 model,
CLIP zero-shot plant gate, PyTorch Grad-CAM, HSV image-based severity estimation,
real weather risk lookup, agronomic knowledge base, and PDF report generation.
"""

from datetime import datetime
import json
import os
from pathlib import Path
import sys
from typing import Optional
import uuid

from fastapi import FastAPI, File, Form, HTTPException, Request, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from PIL import Image, ImageStat, UnidentifiedImageError

BASE_DIR = Path(__file__).resolve().parent.parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from gradcam.efficientnet_gradcam import generate_gradcam_overlay  # noqa: E402
from model.plant_gate import get_plant_gate  # noqa: E402
from model.predict import (  # noqa: E402
    CHECKPOINT_PATH,
    LABELS_PATH,
    load_model,
    predict as predict_efficientnet,
)
from reports.pdf_report_generator import generate_pdf_report  # noqa: E402
from severity.severity_estimation import estimate_severity  # noqa: E402
from weather.weather_risk import assess_disease_risk, get_weather  # noqa: E402

UPLOAD_DIR = BASE_DIR / "website" / "static" / "uploads"
PDF_DIR = BASE_DIR / "website" / "static" / "reports"
OUTPUT_DIR = BASE_DIR / "outputs"
STATIC_DIR = BASE_DIR / "website" / "static"
FRONTEND_DIST = BASE_DIR / "frontend" / "dist"
KNOWLEDGE_BASE_PATH = BASE_DIR / "knowledge_base" / "disease_database.json"

UPLOAD_DIR.mkdir(parents=True, exist_ok=True)
PDF_DIR.mkdir(parents=True, exist_ok=True)
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

ALLOWED_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp"}
MIN_WIDTH = 100
MIN_HEIGHT = 100
MIN_CONFIDENCE = 0.60
MIN_TOP1_TOP2_GAP = 0.20

_CHECKPOINT_CANDIDATES = [
    BASE_DIR / "model" / "checkpoints" / "generalized_model.pth",
    BASE_DIR / "model" / "checkpoints" / "best_model.pth",
]


def _active_checkpoint_path() -> Path:
    for candidate in _CHECKPOINT_CANDIDATES:
        if candidate.exists():
            return candidate
    return CHECKPOINT_PATH


def _is_model_available() -> bool:
    return _active_checkpoint_path().exists() and LABELS_PATH.exists()


def _load_knowledge_base() -> dict:
    if not KNOWLEDGE_BASE_PATH.exists():
        return {}
    with KNOWLEDGE_BASE_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)


def _humanize_class_name(class_name: str) -> dict:
    if "___" in class_name:
        plant_raw, disease_raw = class_name.split("___", 1)
    else:
        plant_raw, disease_raw = class_name, ""

    plant = plant_raw.replace("_", " ").replace(",", "").strip()
    disease = disease_raw.replace("_", " ").strip()

    if disease.lower() == "healthy":
        display = f"Healthy {plant} Leaf"
    elif disease:
        display = f"{plant} — {disease}"
    else:
        display = plant

    return {"plant": plant, "disease": disease or "Healthy", "display": display}


def _validate_image_quality(image_path: Path) -> Optional[dict]:
    try:
        with Image.open(image_path) as img:
            img.verify()

        with Image.open(image_path) as img:
            rgb = img.convert("RGB")
            width, height = rgb.size
            if width < MIN_WIDTH or height < MIN_HEIGHT:
                return {
                    "valid": False,
                    "status": "rejected",
                    "prediction_status": "rejected",
                    "reason": "image_too_small",
                    "message": (
                        f"Image resolution ({width}x{height}) is too small. "
                        "Please upload a clearer, higher-resolution crop or leaf image."
                    ),
                }

            stat = ImageStat.Stat(rgb)
            brightness = sum(stat.mean) / 3.0
            if brightness < 8 or brightness > 248:
                return {
                    "valid": False,
                    "status": "rejected",
                    "prediction_status": "rejected",
                    "reason": "poor_image_quality",
                    "message": (
                        "The image is too dark or too bright. "
                        "Please upload a clearer crop or leaf photo."
                    ),
                }
    except (UnidentifiedImageError, OSError):
        return {
            "valid": False,
            "status": "rejected",
            "prediction_status": "rejected",
            "reason": "invalid_image",
            "message": "The uploaded file is not a valid readable image.",
        }

    return None


app = FastAPI(
    title="AgriVision + AgriSmart-AI API",
    description="Plant disease detection powered by AgriSmart-AI EfficientNet-B0 and CLIP plant gate.",
    version="2.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/outputs", StaticFiles(directory=str(OUTPUT_DIR)), name="outputs")
app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")
if (FRONTEND_DIST / "assets").exists():
    app.mount("/assets", StaticFiles(directory=str(FRONTEND_DIST / "assets")), name="assets")


@app.get("/health")
def health():
    ckpt = _active_checkpoint_path()
    model_ready = _is_model_available()
    classes_count = 0
    if LABELS_PATH.exists():
        with LABELS_PATH.open("r", encoding="utf-8") as f:
            classes_count = len(json.load(f))

    gate_ready = get_plant_gate() is not None
    return {
        "status": "healthy" if model_ready else "model_not_ready",
        "model_ready": model_ready,
        "plant_gate_ready": gate_ready,
        "architecture": "EfficientNet-B0 (AgriSmart-AI)",
        "plant_gate": "CLIP ViT-B/32 zero-shot",
        "classes_count": classes_count,
        "checkpoint_path": str(ckpt) if ckpt.exists() else None,
    }


async def _handle_predict(
    upload: UploadFile,
    lat: Optional[str] = None,
    lon: Optional[str] = None,
):
    filename = upload.filename or ""
    suffix = Path(filename).suffix.lower()
    if suffix not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Invalid file format. Please upload a PNG, JPG, JPEG, or WEBP image.",
        )

    if not _is_model_available():
        return JSONResponse(
            status_code=200,
            content={
                "success": False,
                "status": "model_not_ready",
                "prediction_status": "model_not_ready",
                "message": (
                    "The pretrained EfficientNet-B0 checkpoint is missing. "
                    "Run 'python scripts/download_model.py' first."
                ),
            },
        )

    unique_stem = uuid.uuid4().hex
    save_name = f"{unique_stem}{suffix}"
    save_path = UPLOAD_DIR / save_name

    content = await upload.read()
    save_path.write_bytes(content)

    # 1. Image readability & quality checks
    quality_rejection = _validate_image_quality(save_path)
    if quality_rejection is not None:
        save_path.unlink(missing_ok=True)
        return JSONResponse(
            status_code=200,
            content={"success": False, **quality_rejection},
        )

    # 2. Fail-closed CLIP zero-shot Plant Gate
    gate = get_plant_gate()
    if gate is None:
        save_path.unlink(missing_ok=True)
        return JSONResponse(
            status_code=200,
            content={
                "success": False,
                "valid": False,
                "status": "validation_service_unavailable",
                "prediction_status": "rejected",
                "reason": "plant_gate_unavailable",
                "message": (
                    "The CLIP plant validation layer could not be loaded, so diagnosis was "
                    "safely refused (fail-closed)."
                ),
            },
        )

    gate_result = gate.classify(save_path)
    if not gate_result["is_plant"]:
        save_path.unlink(missing_ok=True)
        return JSONResponse(
            status_code=200,
            content={
                "success": False,
                "valid": False,
                "status": "rejected",
                "prediction_status": "rejected",
                "reason": "not_crop",
                "message": "Please upload a clear image of a crop, plant, or leaf.",
                "details": {
                    "plant_score_percent": gate_result["plant_score_percent"],
                    "non_plant_score_percent": gate_result["non_plant_score_percent"],
                    "top_category": gate_result["top_category"],
                },
            },
        )

    # 3. EfficientNet-B0 pretrained inference
    class_label, confidence, top_predictions = predict_efficientnet(save_path, top_k=3)
    _, classes = load_model()
    pred_index = classes.index(class_label)

    top1_conf = top_predictions[0]["confidence"]
    top2_conf = top_predictions[1]["confidence"] if len(top_predictions) > 1 else 0.0
    prediction_gap = top1_conf - top2_conf
    is_reliable = top1_conf >= MIN_CONFIDENCE and prediction_gap >= MIN_TOP1_TOP2_GAP

    if is_reliable:
        prediction_status = "accepted"
        validation_message = (
            "The model produced a sufficiently decisive prediction. "
            "Confidence reflects softmax probability, not guaranteed accuracy."
        )
    else:
        prediction_status = "uncertain"
        validation_message = (
            "The model is uncertain about this prediction (low confidence or close alternatives). "
            "Please upload a clearer, closer image of the leaf."
        )

    names = _humanize_class_name(class_label)
    formatted_top_k = []
    for entry in top_predictions:
        entry_names = _humanize_class_name(entry["class"])
        formatted_top_k.append({
            "class": entry["class"],
            "display_name": entry_names["display"],
            "plant": entry_names["plant"],
            "disease": entry_names["disease"],
            "confidence": entry["confidence_percent"],
            "confidence_score": entry["confidence"],
        })

    timestamp_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    result = {
        "image": filename or save_name,
        "timestamp": timestamp_str,
        "status": "success",
        "prediction_status": prediction_status,
        "validation_message": validation_message,
        "uncertain": prediction_status == "uncertain",
        "plant_gate": gate_result,
        "uploaded_image_url": f"/static/uploads/{save_name}",
        "_local_image_path": str(save_path),
        "prediction": {
            "class": class_label,
            "plant": names["plant"],
            "disease": names["disease"],
            "display_name": names["display"],
            "confidence": round(confidence * 100, 2),
            "confidence_score": round(confidence, 4),
            "prediction_gap_percent": round(prediction_gap * 100, 2),
            "top_k": formatted_top_k,
        },
        "crop": names["plant"],
        "disease": names["disease"],
        "confidence": round(confidence, 4),
        "confidence_percent": round(confidence * 100, 2),
        "top_predictions": top_predictions,
    }

    # 4. Knowledge base lookup (only treat as definitive advisory when accepted)
    kb = _load_knowledge_base()
    if prediction_status == "accepted":
        result["disease_info"] = kb.get(class_label) or {
            "note": "No knowledge-base entry available for this class."
        }
    else:
        result["disease_info"] = None

    # 5. Real EfficientNet-B0 Grad-CAM
    try:
        gradcam_info = generate_gradcam_overlay(
            save_path,
            target_class_index=pred_index,
            output_filename=f"gradcam_{unique_stem}.jpg",
        )
        result["gradcam"] = gradcam_info
        result["gradcam_image"] = f"outputs/{gradcam_info['filename']}"
    except Exception as exc:
        result["gradcam"] = None
        result["gradcam_image"] = None
        result["gradcam_error"] = f"Grad-CAM could not be generated: {exc}"

    # 6. Independent HSV image-based severity estimation
    try:
        severity = estimate_severity(str(save_path))
        severity["method"] = "HSV color-threshold image processing (independent of EfficientNet-B0)"
        result["severity"] = severity
    except Exception as exc:
        result["severity"] = {"error": str(exc)}

    # 7. Real weather risk (only when valid coordinates are supplied)
    lat_val, lon_val = None, None
    try:
        if lat not in (None, "") and lon not in (None, ""):
            lat_val = float(lat)
            lon_val = float(lon)
    except ValueError:
        lat_val, lon_val = None, None

    if lat_val is not None and lon_val is not None:
        try:
            weather = get_weather(lat_val, lon_val)
            result["weather"] = weather
            result["weather_risk"] = assess_disease_risk(weather)
        except Exception as exc:
            result["weather"] = None
            result["weather_risk"] = None
            result["weather_error"] = str(exc)

    # 8. Generate PDF report
    try:
        pdf_name = f"{unique_stem}.pdf"
        pdf_path = PDF_DIR / pdf_name
        generate_pdf_report(result, str(pdf_path))
        result["pdf_url"] = f"/static/reports/{pdf_name}"
    except Exception as exc:
        result["pdf_url"] = None
        result["pdf_error"] = str(exc)

    result.pop("_local_image_path", None)

    return JSONResponse(
        status_code=200,
        content={
            "success": True,
            "prediction_status": prediction_status,
            "data": result,
        },
    )


@app.post("/predict")
async def predict_endpoint(
    request: Request,
    file: Optional[UploadFile] = File(None),
    image: Optional[UploadFile] = File(None),
    lat: Optional[str] = Form(None),
    lon: Optional[str] = Form(None),
):
    upload = file or image
    if upload is None:
        raise HTTPException(status_code=400, detail="No image file provided in request.")
    return await _handle_predict(upload, lat=lat, lon=lon)


@app.post("/api/predict")
async def api_predict_endpoint(
    request: Request,
    file: Optional[UploadFile] = File(None),
    image: Optional[UploadFile] = File(None),
    lat: Optional[str] = Form(None),
    lon: Optional[str] = Form(None),
):
    upload = file or image
    if upload is None:
        raise HTTPException(status_code=400, detail="No image file provided in request.")
    return await _handle_predict(upload, lat=lat, lon=lon)


@app.get("/")
def serve_index():
    index_file = FRONTEND_DIST / "index.html"
    if index_file.exists():
        return FileResponse(str(index_file))
    return {"message": "AgriVision + AgriSmart-AI FastAPI backend is running."}


@app.get("/{full_path:path}")
def serve_spa(full_path: str):
    target = FRONTEND_DIST / full_path
    if target.is_file():
        return FileResponse(str(target))
    index_file = FRONTEND_DIST / "index.html"
    if index_file.exists():
        return FileResponse(str(index_file))
    raise HTTPException(status_code=404, detail="Not found")


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(app, host="127.0.0.1", port=8000)
