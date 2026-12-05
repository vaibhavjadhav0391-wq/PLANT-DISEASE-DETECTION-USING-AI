"""
main.py
-------
Root FastAPI application powered exclusively by AgriSmart-AI India
(DINOv2 ViT-B/14, 59 crops / 387 classes), paired with CLIP ViT-B/32
fail-closed plant gate, HSV severity estimation, live weather risk,
agronomic advisory, and downloadable PDF report generation.
"""

from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
import json
import os
from pathlib import Path
import re
import sys
import tempfile
import threading
from typing import Optional
import uuid

from dotenv import load_dotenv
from fastapi import FastAPI, File, Form, HTTPException, UploadFile
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse, JSONResponse
from fastapi.staticfiles import StaticFiles
from PIL import Image, ImageStat, UnidentifiedImageError

BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

load_dotenv(BASE_DIR / ".env")

from backend.india_model_service import (  # noqa: E402
    get_india_model_status,
    is_india_model_available,
    predict_india,
    warmup_india_model,
)
from model.plant_gate import get_plant_gate  # noqa: E402
from reports.pdf_report_generator import generate_pdf_report  # noqa: E402
from reports.translations import normalize_lang  # noqa: E402
from severity.severity_estimation import estimate_severity  # noqa: E402
from weather.weather_risk import assess_disease_risk, get_weather  # noqa: E402

FRONTEND_DIST = BASE_DIR / "frontend" / "dist"
KNOWLEDGE_BASE_PATH = BASE_DIR / "knowledge_base" / "disease_database.json"


def _resolve_writable_static_dir() -> Path:
    preferred = BASE_DIR / "website" / "static"
    try:
        (preferred / "uploads").mkdir(parents=True, exist_ok=True)
        (preferred / "reports").mkdir(parents=True, exist_ok=True)
        probe = preferred / "uploads" / ".write_test"
        probe.write_text("ok", encoding="utf-8")
        probe.unlink(missing_ok=True)
        return preferred
    except OSError:
        fallback = Path(tempfile.gettempdir()) / "agrivision_static"
        (fallback / "uploads").mkdir(parents=True, exist_ok=True)
        (fallback / "reports").mkdir(parents=True, exist_ok=True)
        return fallback


STATIC_DIR = _resolve_writable_static_dir()
UPLOAD_DIR = STATIC_DIR / "uploads"
PDF_DIR = STATIC_DIR / "reports"

ALLOWED_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp"}
MIN_WIDTH = 100
MIN_HEIGHT = 100

# Serializes PyTorch CPU inference calls to prevent OpenMP thread contention
_TORCH_LOCK = threading.Lock()

_CROP_ALIASES = {
    "corn maize": "corn",
    "maize": "corn",
    "pepper bell": "bell pepper",
    "brinjal eggplant": "brinjal",
    "eggplant": "brinjal",
}


def _clean_text(value: Optional[str]) -> str:
    if not value:
        return ""
    cleaned = re.sub(r"[_\-,()]+", " ", value.lower())
    return re.sub(r"\s+", " ", cleaned).strip()


def _norm_crop(value: Optional[str]) -> str:
    c = _clean_text(value)
    return _CROP_ALIASES.get(c, c)


def _load_knowledge_base() -> dict:
    if not KNOWLEDGE_BASE_PATH.exists():
        return {}
    with KNOWLEDGE_BASE_PATH.open("r", encoding="utf-8") as f:
        return json.load(f)


def _lookup_kb_entry(kb: dict, crop: Optional[str], disease: Optional[str]) -> Optional[dict]:
    """Matches normalized (crop, disease) against entries in disease_database.json."""
    target_crop = _norm_crop(crop)
    target_dis = _clean_text(disease)
    if not target_crop or not target_dis:
        return None
    for key, val in kb.items():
        if "___" not in key:
            continue
        k_crop, k_dis = key.split("___", 1)
        if _norm_crop(k_crop) == target_crop and _clean_text(k_dis) == target_dis:
            return val
    return None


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


def _parse_coords(lat: Optional[str], lon: Optional[str]) -> tuple[Optional[float], Optional[float]]:
    try:
        if lat not in (None, "") and lon not in (None, ""):
            return float(lat), float(lon)
    except ValueError:
        pass
    return None, None


app = FastAPI(
    title="AgriVision AI — Crop Disease Detection API",
    description="Plant disease diagnosis powered by AgriSmart-AI India (DINOv2 ViT-B/14, 59 crops / 387 classes).",
    version="4.0.0",
)

_frontend_origin = os.getenv("FRONTEND_ORIGIN", "").strip()
if _frontend_origin:
    _allowed_origins = ["http://localhost:5173", "http://127.0.0.1:5173"] + [
        o.strip() for o in _frontend_origin.split(",") if o.strip()
    ]
else:
    _allowed_origins = ["*"]

app.add_middleware(
    CORSMiddleware,
    allow_origins=_allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")
if (FRONTEND_DIST / "assets").exists():
    app.mount("/assets", StaticFiles(directory=str(FRONTEND_DIST / "assets")), name="assets")


@app.on_event("startup")
def startup_warmup():
    warmup_india_model()
    get_plant_gate()


@app.get("/health")
@app.get("/api/health")
def health():
    india_status = get_india_model_status()
    gate_ready = get_plant_gate() is not None
    ready = india_status["ready"]
    return {
        "status": "healthy" if ready else "model_not_ready",
        "model_ready": ready,
        "india_model_ready": ready,
        "india_crops_count": india_status["crops_count"],
        "india_classes_count": india_status["classes_count"],
        "plant_gate_ready": gate_ready,
        "architecture": india_status["backbone"],
        "plant_gate": "CLIP ViT-B/32 zero-shot",
    }


@app.get("/api/models/status")
def models_status():
    return {
        "active_engine": "agrismart_india",
        "agrismart_india": get_india_model_status(),
        "plant_gate": {
            "ready": get_plant_gate() is not None,
            "model": "CLIP ViT-B/32 zero-shot",
        },
    }


async def _handle_predict(
    upload: UploadFile,
    lat: Optional[str] = None,
    lon: Optional[str] = None,
    lang: Optional[str] = "en",
):
    norm_lang = normalize_lang(lang)
    filename = upload.filename or "leaf.jpg"
    suffix = Path(filename).suffix.lower()
    if suffix not in ALLOWED_EXTENSIONS:
        raise HTTPException(
            status_code=400,
            detail="Invalid file format. Please upload a PNG, JPG, JPEG, or WEBP image.",
        )

    if not is_india_model_available():
        return JSONResponse(
            status_code=200,
            content={
                "success": False,
                "status": "model_not_ready",
                "prediction_status": "model_not_ready",
                "message": (
                    "The DINOv2 India model checkpoint (model/india/model.pt) is missing or disabled. "
                    "Run 'python scripts/download_india_model.py' and ensure ENABLE_INDIA_MODEL=true."
                ),
            },
        )

    unique_stem = uuid.uuid4().hex
    save_name = f"{unique_stem}{suffix}"
    save_path = UPLOAD_DIR / save_name
    image_bytes = await upload.read()
    save_path.write_bytes(image_bytes)

    quality_rejection = _validate_image_quality(save_path)
    if quality_rejection is not None:
        save_path.unlink(missing_ok=True)
        return JSONResponse(status_code=200, content={"success": False, **quality_rejection})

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
                "message": "The CLIP plant validation layer could not be loaded (fail-closed).",
            },
        )

    with _TORCH_LOCK:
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

    lat_val, lon_val = _parse_coords(lat, lon)

    def _run_india():
        with _TORCH_LOCK:
            return predict_india(save_path)

    def _run_severity():
        try:
            sev = estimate_severity(str(save_path))
            sev["method"] = "HSV color-threshold image processing (independent of AgriSmart-AI)"
            return sev
        except Exception as exc:
            return {"error": str(exc)}

    def _run_weather():
        if lat_val is None or lon_val is None:
            return None, None, None
        try:
            w = get_weather(lat_val, lon_val)
            return w, assess_disease_risk(w), None
        except Exception as exc:
            return None, None, str(exc)

    with ThreadPoolExecutor(max_workers=3) as pool:
        fut_india = pool.submit(_run_india)
        fut_severity = pool.submit(_run_severity)
        fut_weather = pool.submit(_run_weather)

        india_res = fut_india.result()
        severity_res = fut_severity.result()
        weather_res, weather_risk_res, weather_err = fut_weather.result()

    if not india_res.get("available"):
        save_path.unlink(missing_ok=True)
        return JSONResponse(
            status_code=200,
            content={
                "success": False,
                "status": india_res.get("status", "error"),
                "prediction_status": india_res.get("status", "error"),
                "message": india_res.get("message") or "AgriSmart-AI inference failed.",
            },
        )

    pred_status = india_res["status"]
    is_reliable = pred_status == "accepted"

    prediction_payload = {
        "engine": "AgriSmart-AI India (DINOv2 ViT-B/14 · 59 Crops / 387 Classes)",
        "class": india_res["class"],
        "plant": india_res["crop"],
        "disease": india_res["disease"],
        "healthy": india_res["healthy"],
        "crop_has_healthy_class": india_res["crop_has_healthy_class"],
        "display_name": india_res["display_name"],
        "confidence": india_res["confidence"],
        "confidence_score": india_res["confidence_score"],
        "prediction_gap_percent": india_res["prediction_gap_percent"],
        "crop_confidence_percent": india_res["crop_confidence_percent"],
        "crop_ambiguous": india_res["crop_ambiguous"],
        "top_k": india_res["top_k"],
        "processing_time_ms": india_res["processing_time_ms"],
    }

    kb = _load_knowledge_base()
    disease_info = None
    if is_reliable:
        matched_kb = _lookup_kb_entry(kb, india_res["crop"], india_res["disease"])
        disease_info = matched_kb or {
            "plant": india_res["crop"],
            "disease": india_res["disease"],
            "note": (
                f"Detected {india_res['display_name']} in the 59-crop Indian taxonomy. "
                "Detailed local treatment guidance is not yet listed in disease_database.json."
            ),
        }

    timestamp_str = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    result = {
        "image": filename or save_name,
        "timestamp": timestamp_str,
        "language": norm_lang,
        "report_id": unique_stem,
        "status": "success",
        "prediction_status": pred_status,
        "validation_message": india_res["message"],
        "uncertain": not is_reliable,
        "uploaded_image_url": f"/static/uploads/{save_name}",
        "_local_image_path": str(save_path),
        "prediction": prediction_payload,
        "severity": severity_res,
        "weather": weather_res,
        "weather_risk": weather_risk_res,
        "weather_error": weather_err,
        "disease_info": disease_info,
    }

    try:
        meta_path = PDF_DIR / f"{unique_stem}.json"
        meta_path.write_text(json.dumps(result, ensure_ascii=False), encoding="utf-8")
        pdf_name = f"{unique_stem}_{norm_lang}.pdf"
        pdf_path = PDF_DIR / pdf_name
        generate_pdf_report(result, str(pdf_path), lang=norm_lang)
        result["pdf_url"] = f"/api/report/{unique_stem}?lang={norm_lang}"
    except Exception as exc:
        result["pdf_url"] = None
        result["pdf_error"] = str(exc)

    result.pop("_local_image_path", None)

    return JSONResponse(
        status_code=200,
        content={
            "success": True,
            "prediction_status": pred_status,
            "data": result,
        },
    )


@app.get("/api/report/{report_id}")
def get_localized_report(report_id: str, lang: str = "en"):
    if not re.fullmatch(r"[a-f0-9]{32}", report_id):
        raise HTTPException(status_code=400, detail="Invalid report identifier.")
    norm_lang = normalize_lang(lang)
    meta_path = PDF_DIR / f"{report_id}.json"
    if not meta_path.exists():
        raise HTTPException(status_code=404, detail="Report data not found.")

    pdf_path = PDF_DIR / f"{report_id}_{norm_lang}.pdf"
    if not pdf_path.exists():
        stored = json.loads(meta_path.read_text(encoding="utf-8"))
        generate_pdf_report(stored, str(pdf_path), lang=norm_lang)

    return FileResponse(
        str(pdf_path),
        media_type="application/pdf",
        filename=f"AgriVision_Report_{norm_lang}.pdf",
    )


@app.post("/predict")
@app.post("/api/predict")
async def predict_endpoint(
    file: Optional[UploadFile] = File(None),
    image: Optional[UploadFile] = File(None),
    lat: Optional[str] = Form(None),
    lon: Optional[str] = Form(None),
    lang: Optional[str] = Form("en"),
):
    upload = file or image
    if upload is None:
        raise HTTPException(status_code=400, detail="No image file provided in request.")
    return await _handle_predict(upload, lat=lat, lon=lon, lang=lang)


@app.get("/")
def serve_index():
    index_file = FRONTEND_DIST / "index.html"
    if index_file.exists():
        return FileResponse(str(index_file))
    return {"message": "AgriVision AI (AgriSmart-AI India) FastAPI backend is running."}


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

    port = int(os.getenv("PORT", "8000"))
    uvicorn.run(app, host="0.0.0.0" if os.getenv("RENDER") else "127.0.0.1", port=port)
