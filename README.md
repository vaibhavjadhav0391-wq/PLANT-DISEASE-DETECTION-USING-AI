# 🌿 Plant Disease Detection Using AI

**An end-to-end plant disease diagnosis system** — from a single leaf photo to a farmer-ready treatment report, powered by deep learning and explainable AI.

![Python](https://img.shields.io/badge/Python-3.11-blue)
![TensorFlow](https://img.shields.io/badge/TensorFlow-2.15%2B-orange)
![Flask](https://img.shields.io/badge/Flask-Web%20App-lightgrey)
![License](https://img.shields.io/badge/License-MIT-green)

---

## 🔍 What it does

Upload a photo of a crop leaf. AgriVision-AI (powered exclusively by **AgriSmart-AI India**):

1. **Validates the input image** — runs quality checks and a fail-closed CLIP ViT-B/32 zero-shot plant gate to reject non-plant images
2. **Classifies crop & disease** — runs **AgriSmart-AI India** (DINOv2 ViT-B/14, 59 crops / 387 classes) with Top-5 alternatives and confidence/uncertainty gating (`accepted` vs `uncertain`)
3. **Estimates severity** — quantifies discolored leaf area using HSV color thresholding (independent of the neural classifier)
4. **Cross-checks live weather** — correlates temperature and humidity with disease spread risk (OpenWeatherMap or Open-Meteo fallback)
5. **Looks up treatment guidance** — returns structured agronomic advice only when the diagnosis is sufficiently reliable (`accepted`)
6. **Generates a downloadable PDF report** — includes the uploaded image, AgriSmart-AI diagnosis, confidence, Top-5 alternatives, severity, weather risk, and advisory

---

## 🚀 Getting Started

### Prerequisites
```bash
git clone <your-repository-url>
cd <repository-folder>
pip install -r requirements.txt
python scripts/download_india_model.py
```

### Environment Variables (Backend & Frontend)
1. Copy `.env.example` to `.env` for local backend runs (never commit `.env`):
```bash
FRONTEND_ORIGIN=http://localhost:5173
OPENWEATHER_API_KEY=optional_openweather_api_key
ENABLE_INDIA_MODEL=true
```
2. For Vercel frontend deployment, copy `frontend/.env.example` and set:
```bash
VITE_API_BASE_URL=https://your-render-backend.onrender.com
```

### Run FastAPI Backend + React Frontend (Dev)
```bash
# Terminal 1: FastAPI Backend (port 8000)
python backend/main.py

# Terminal 2: React + Vite Frontend (port 5173)
cd frontend
npm install
npm run dev
```
Then open `http://localhost:5173` in your browser.

### API Endpoints
- `GET /api/health` (or `GET /health`) — Backend, AgriSmart-AI India model, and CLIP plant gate status
- `GET /api/models/status` — Detailed status for AgriSmart-AI India (59 crops / 387 classes) and CLIP plant gate
- `POST /api/predict` (or `POST /predict`) — Runs image validation, CLIP plant gate, AgriSmart-AI India inference, HSV severity estimation, optional weather risk, reliable treatment advisory, and PDF report generation

### Deployment (Render + Vercel)
- **Backend (Render):** Use [`render.yaml`](render.yaml) (Standard plan recommended for DINOv2 ViT-B/14 + CLIP ViT-B/32 in RAM; set `FRONTEND_ORIGIN` in Render Environment Variables).
- **Frontend (Vercel):** Deploy `frontend/` with `VITE_API_BASE_URL` pointing to your Render backend URL.

---

## 📁 Historical / Legacy Prototype Notes
> **Historical Reference:** Earlier repository folders (`website/`, `full_pipeline.py`, `inference/`, `gradcam/`, `evaluation/`, `notebooks/`, `saved_models/`) contain the original Flask/Keras 38-class prototype archived for historical reference only. The active web application uses `backend/main.py` (FastAPI) + `frontend/` (React/Vite) + `model/india/` (AgriSmart-AI India 387-class model).

---

## 📁 Project Structure

```
AgriVision-AI/
├── backend/              # FastAPI backend (AgriSmart-AI India + CLIP gate)
├── frontend/             # React + Vite frontend
├── model/india/          # AgriSmart-AI India DINOv2 ViT-B/14 (59 crops / 387 classes)
├── model/plant_gate.py   # CLIP ViT-B/32 fail-closed plant gate
├── severity/             # HSV image-based lesion severity estimation
├── weather/              # Weather-based risk assessment (OpenWeatherMap / Open-Meteo)
├── knowledge_base/       # Agronomic treatment & prevention database
├── reports/              # PDF report generator (ReportLab)
├── scripts/              # Model weight download & SHA-256 verification
└── requirements.txt
```

> **Historical Folders:** `website/`, `full_pipeline.py`, `inference/`, `gradcam/`, `evaluation/`, `notebooks/`, `preprocessing/`, and `saved_models/` remain in the repository strictly as historical records of the original 38-class prototype and are not used by the active application.

---

## 🧰 Tech Stack
- **Deep Learning:** PyTorch, `timm` (AgriSmart-AI India DINOv2 ViT-B/14, 59 crops / 387 classes), `transformers` (CLIP Plant Gate)
- **Computer Vision:** OpenCV (HSV severity estimation)
- **Backend:** FastAPI + Uvicorn
- **Frontend:** React 19 + TypeScript + Vite + Tailwind CSS
- **Reporting:** ReportLab (PDF generation)
- **External Data:** OpenWeatherMap / Open-Meteo APIs

---

## 🗺️ Roadmap
- [ ] Mobile app / camera capture support
- [ ] Multi-leaf batch diagnosis
- [ ] Regional disease-outbreak dashboard using aggregated weather-risk data
- [ ] Model quantization for on-device inference

---

## 📄 License
MIT — see [LICENSE](LICENSE)

## 👥 Project Team Members
- **SHRUTEE BHOSALE** — EN.NO.: `25511510304`
- **PRIYA VISHWNATH TATHE** — EN.NO.: `25511510299`
- **KHUSHI KRUSHNA CHAUDHARI** — EN.NO.: `24651230440`
- **VAISHNAVI SUKHDEV DIVTE** — EN.NO.: `24511510377`