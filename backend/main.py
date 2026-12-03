"""Compatibility wrapper re-exporting FastAPI `app` from root `main.py`."""

import os
from pathlib import Path
import sys

BASE_DIR = Path(__file__).resolve().parent.parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

from main import (  # noqa: E402,F401
    PDF_DIR,
    STATIC_DIR,
    UPLOAD_DIR,
    _handle_predict,
    _load_knowledge_base,
    _lookup_kb_entry,
    app,
    health,
    models_status,
    startup_warmup,
)

if __name__ == "__main__":
    import uvicorn

    port = int(os.getenv("PORT", "8000"))
    uvicorn.run(app, host="0.0.0.0" if os.getenv("RENDER") else "127.0.0.1", port=port)
