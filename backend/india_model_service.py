"""
india_model_service.py
----------------------
Service wrapper around Vatsal2008/AgriSmart-AI's 59-crop / 387-class India
DINOv2 ViT-B/14 model (`model/india/predict.py`).

Uses the official model checkpoint, preprocessing transform, and label/crop
mappings directly without duplicating training/architecture code.
"""

import os
from pathlib import Path
import time
from typing import Optional

from model.india import predict as india_predict

PROJECT_ROOT = Path(__file__).resolve().parent.parent
INDIA_WEIGHTS_PATH = PROJECT_ROOT / "model" / "india" / "model.pt"
INDIA_CROPS_PATH = PROJECT_ROOT / "model" / "india" / "crops.json"

# Thresholds aligned with AgriSmart-AI reliability and crop-margin checks
CROP_SURE = 0.50
CROP_MARGIN = 0.35
MIN_CLASS_CONFIDENCE = 0.45
MIN_CLASS_GAP = 0.15

_load_error: Optional[str] = None
_loaded: bool = False


def _is_enabled() -> bool:
    return os.getenv("ENABLE_INDIA_MODEL", "true").strip().lower() not in {"0", "false", "no"}


def _format_crop_name(raw_crop: str) -> str:
    return raw_crop.replace("_", " ").strip().title()


def _ensure_india_weights() -> Optional[str]:
    if INDIA_WEIGHTS_PATH.exists():
        return None
    try:
        from scripts.download_india_model import download_india_model

        download_india_model()
        return None
    except Exception as exc:
        return f"India model checkpoint missing and auto-download failed: {exc}"


def is_india_model_available() -> bool:
    return _is_enabled() and INDIA_WEIGHTS_PATH.exists()


def warmup_india_model() -> tuple[bool, Optional[str]]:
    global _loaded, _load_error
    if not _is_enabled():
        _load_error = "Disabled via ENABLE_INDIA_MODEL=false"
        return False, _load_error
    dl_err = _ensure_india_weights()
    if dl_err or not INDIA_WEIGHTS_PATH.exists():
        _load_error = dl_err or "India model checkpoint (model/india/model.pt) not found."
        return False, _load_error
    try:
        india_predict.load(str(INDIA_WEIGHTS_PATH))
        _loaded = True
        _load_error = None
        return True, None
    except Exception as exc:
        _load_error = f"{type(exc).__name__}: {exc}"
        _loaded = False
        return False, _load_error


def get_india_model_status() -> dict:
    available = is_india_model_available()
    crops_count = 0
    classes_count = 0
    if _loaded:
        _, _, labels, crop_classes = india_predict.load(str(INDIA_WEIGHTS_PATH))
        crops_count = len(crop_classes)
        classes_count = len(labels)
    elif INDIA_CROPS_PATH.exists():
        import json
        crops_data = json.loads(INDIA_CROPS_PATH.read_text(encoding="utf-8"))
        crops_count = len(crops_data)
        classes_count = sum(len(v) for v in crops_data.values())

    return {
        "enabled": _is_enabled(),
        "ready": available and _loaded,
        "checkpoint_exists": INDIA_WEIGHTS_PATH.exists(),
        "checkpoint_path": str(INDIA_WEIGHTS_PATH) if INDIA_WEIGHTS_PATH.exists() else None,
        "crops_count": crops_count,
        "classes_count": classes_count,
        "backbone": "DINOv2 ViT-B/14 (AgriSmart-AI India v1)",
        "error": _load_error,
    }


def predict_india(image_path: Path, crop_hint: Optional[str] = None) -> dict:
    t0 = time.perf_counter()
    if not _is_enabled():
        return {
            "engine": "AgriSmart-AI India",
            "available": False,
            "status": "disabled",
            "message": "India 387-class model is disabled via ENABLE_INDIA_MODEL.",
            "crop": None,
            "disease": None,
            "confidence": None,
            "top_k": [],
            "processing_time_ms": round((time.perf_counter() - t0) * 1000, 1),
        }

    if not INDIA_WEIGHTS_PATH.exists():
        return {
            "engine": "AgriSmart-AI India",
            "available": False,
            "status": "model_not_ready",
            "message": "India checkpoint missing. Run 'python scripts/download_india_model.py'.",
            "crop": None,
            "disease": None,
            "confidence": None,
            "top_k": [],
            "processing_time_ms": round((time.perf_counter() - t0) * 1000, 1),
        }

    try:
        use_tta = os.getenv("INDIA_TTA", "false").strip().lower() in {"1", "true", "yes"}
        probs = india_predict.predict_proba(
            str(image_path),
            crop=crop_hint,
            weights=str(INDIA_WEIGHTS_PATH),
            tta=use_tta,
        )
    except Exception as exc:
        return {
            "engine": "AgriSmart-AI India",
            "available": False,
            "status": "error",
            "message": f"India model inference failed: {exc}",
            "crop": None,
            "disease": None,
            "confidence": None,
            "top_k": [],
            "processing_time_ms": round((time.perf_counter() - t0) * 1000, 1),
        }

    # Aggregate crop-level probability mass across all 59 crops
    crop_agg: dict[str, float] = {}
    for label, p in probs.items():
        raw_crop = label.split("::", 1)[0]
        crop_agg[raw_crop] = crop_agg.get(raw_crop, 0.0) + p

    ranked_crops = sorted(crop_agg.items(), key=lambda kv: -kv[1])
    top_crop_raw, top_crop_prob = ranked_crops[0]
    second_crop_prob = ranked_crops[1][1] if len(ranked_crops) > 1 else 0.0
    crop_ambiguous = (
        len(ranked_crops) > 1
        and (top_crop_prob < CROP_SURE or (top_crop_prob - second_crop_prob) < CROP_MARGIN)
    )

    ranked_classes = sorted(probs.items(), key=lambda kv: -kv[1])
    top5 = []
    for full_label, prob in ranked_classes[:5]:
        c_raw, d_raw = full_label.split("::", 1)
        c_disp = _format_crop_name(c_raw)
        is_healthy = d_raw.strip().lower() == "healthy"
        top5.append({
            "class": full_label,
            "crop_raw": c_raw,
            "crop": c_disp,
            "disease": d_raw,
            "healthy": is_healthy,
            "display_name": f"Healthy {c_disp} Leaf" if is_healthy else f"{c_disp} — {d_raw}",
            "confidence": round(prob * 100, 2),
            "confidence_score": round(prob, 4),
        })

    best = top5[0]
    second_prob = top5[1]["confidence_score"] if len(top5) > 1 else 0.0
    gap = best["confidence_score"] - second_prob
    is_reliable = (
        not crop_ambiguous
        and best["confidence_score"] >= MIN_CLASS_CONFIDENCE
        and gap >= MIN_CLASS_GAP
    )

    _, _, _, crop_classes = india_predict.load(str(INDIA_WEIGHTS_PATH))
    _, _, labels, _ = india_predict.load(str(INDIA_WEIGHTS_PATH))
    crop_labels_for_best = [labels[i].split("::", 1)[1] for i in crop_classes.get(best["crop_raw"], [])]
    crop_has_healthy_class = any(lbl.strip().lower() == "healthy" for lbl in crop_labels_for_best)

    elapsed_ms = round((time.perf_counter() - t0) * 1000, 1)
    pred_status = "accepted" if is_reliable else "uncertain"

    return {
        "engine": "AgriSmart-AI India",
        "available": True,
        "status": pred_status,
        "prediction_status": pred_status,
        "uncertain": pred_status == "uncertain",
        "crop": best["crop"],
        "crop_raw": best["crop_raw"],
        "disease": best["disease"],
        "healthy": best["healthy"],
        "crop_has_healthy_class": crop_has_healthy_class,
        "class": best["class"],
        "display_name": best["display_name"],
        "confidence": best["confidence"],
        "confidence_score": best["confidence_score"],
        "prediction_gap_percent": round(gap * 100, 2),
        "crop_confidence_percent": round(top_crop_prob * 100, 2),
        "crop_ambiguous": crop_ambiguous,
        "top_crops": [
            {"crop": _format_crop_name(c), "crop_raw": c, "confidence": round(p * 100, 2)}
            for c, p in ranked_crops[:3]
        ],
        "top_k": top5,
        "processing_time_ms": elapsed_ms,
        "message": (
            "Sufficiently decisive prediction across 387 classes."
            if is_reliable
            else "Low class separation or crop ambiguity across 59 Indian crops; manual verification advised."
        ),
    }
