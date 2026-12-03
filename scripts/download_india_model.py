import hashlib
import json
from pathlib import Path
import requests

PROJECT_ROOT = Path(__file__).resolve().parents[1]
INDIA_DIR = PROJECT_ROOT / "model" / "india"
WEIGHTS_META = INDIA_DIR / "weights.json"
MODEL_PATH = INDIA_DIR / "model.pt"


def calculate_sha256(path: Path) -> str:
    sha256 = hashlib.sha256()
    with path.open("rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            sha256.update(chunk)
    return sha256.hexdigest().lower()


def download_india_model() -> None:
    meta = json.loads(WEIGHTS_META.read_text(encoding="utf-8"))
    url = meta["url"]
    expected_sha = meta["sha256"].lower()

    INDIA_DIR.mkdir(parents=True, exist_ok=True)
    if MODEL_PATH.exists():
        actual = calculate_sha256(MODEL_PATH)
        if actual == expected_sha:
            print(f"India model already verified at {MODEL_PATH}", flush=True)
            return
        print("Existing India model SHA-256 mismatch; re-downloading...", flush=True)

    tmp_path = MODEL_PATH.with_suffix(".pt.download")
    print(f"Downloading AgriSmart-AI India model ({meta.get('size_mb')} MB)...", flush=True)
    print(f"Source: {url}", flush=True)
    try:
        with requests.get(
            url,
            stream=True,
            timeout=60,
            headers={"User-Agent": "AgriVision-ModelDownloader"},
        ) as resp:
            resp.raise_for_status()
            total = int(resp.headers.get("content-length") or 0)
            downloaded = 0
            next_report = 25 * 1024 * 1024
            with tmp_path.open("wb") as out:
                for chunk in resp.iter_content(chunk_size=1024 * 1024):
                    if not chunk:
                        continue
                    out.write(chunk)
                    downloaded += len(chunk)
                    if downloaded >= next_report:
                        pct = (downloaded / total * 100) if total else 0
                        print(f"Downloaded {downloaded / (1024 * 1024):.1f} MB ({pct:.1f}%)", flush=True)
                        next_report += 25 * 1024 * 1024
        print("Download complete. Verifying SHA-256...", flush=True)
        actual = calculate_sha256(tmp_path)
        if actual != expected_sha:
            tmp_path.unlink(missing_ok=True)
            raise RuntimeError(
                f"SHA-256 verification failed.\nExpected: {expected_sha}\nActual:   {actual}"
            )
        tmp_path.replace(MODEL_PATH)
        print(f"SHA-256 verification passed. Saved to: {MODEL_PATH}", flush=True)
    except Exception:
        tmp_path.unlink(missing_ok=True)
        raise


if __name__ == "__main__":
    download_india_model()
