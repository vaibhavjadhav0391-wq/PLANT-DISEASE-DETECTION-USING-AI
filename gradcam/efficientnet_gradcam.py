"""
efficientnet_gradcam.py
-----------------------
Real Grad-CAM explainability for the AgriSmart-AI EfficientNet-B0 PyTorch model.
Extracts activations and gradients directly from the final convolutional feature
block (`model.model.features[-1]`) without random or static fallbacks.
"""

from pathlib import Path
import cv2
import numpy as np
import torch
from PIL import Image

from model.predict import get_device, load_model
from model.preprocessing import get_val_transform

PROJECT_ROOT = Path(__file__).resolve().parent.parent
OUTPUT_DIR = PROJECT_ROOT / "outputs"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)


def generate_gradcam_overlay(
    image_path: str | Path,
    target_class_index: int | None = None,
    output_filename: str | None = None,
    alpha: float = 0.5,
) -> dict:
    """
    Computes a Grad-CAM heatmap from EfficientNet-B0's final convolutional block
    and overlays it on the original image using intensity-scaled JET coloring.
    """
    image_path = Path(image_path)
    if not image_path.exists():
        raise FileNotFoundError(f"Image not found for Grad-CAM: {image_path}")

    device = get_device()
    model, classes = load_model(device)
    model.eval()

    target_layer = model.model.features[-1]
    activations = {}

    def forward_hook(_module, _inp, output):
        activations["value"] = output
        if output.requires_grad:
            output.retain_grad()

    handle = target_layer.register_forward_hook(forward_hook)

    try:
        pil_img = Image.open(image_path).convert("RGB")
        transform = get_val_transform()
        input_tensor = transform(pil_img).unsqueeze(0).to(device)
        input_tensor.requires_grad_(True)

        model.zero_grad(set_to_none=True)
        with torch.enable_grad():
            logits = model(input_tensor)
            if target_class_index is None:
                target_class_index = int(torch.argmax(logits, dim=1).item())
            score = logits[0, target_class_index]
            score.backward()

        act = activations.get("value")
        if act is None or act.grad is None:
            raise RuntimeError("Grad-CAM failed to capture activations or gradients from EfficientNet-B0.")

        # Global-average-pool gradients across spatial dimensions (H, W)
        grads = act.grad[0]            # (C, H, W)
        fmap = act[0].detach()         # (C, H, W)
        weights = grads.detach().mean(dim=(1, 2))  # (C,)

        cam = torch.sum(weights[:, None, None] * fmap, dim=0)
        cam = torch.relu(cam)
        cam_np = cam.cpu().numpy()

        max_val = float(cam_np.max())
        if max_val <= 1e-8:
            raise RuntimeError("Grad-CAM produced a zero activation map for this input.")
        cam_np = cam_np / max_val

        orig_rgb = np.array(pil_img).astype(np.float32)
        heatmap_resized = cv2.resize(cam_np, (orig_rgb.shape[1], orig_rgb.shape[0]))
        heatmap_resized = np.clip(heatmap_resized, 0.0, 1.0)

        heatmap_uint8 = np.uint8(255 * heatmap_resized)
        heatmap_bgr = cv2.applyColorMap(heatmap_uint8, cv2.COLORMAP_JET)
        heatmap_rgb = cv2.cvtColor(heatmap_bgr, cv2.COLOR_BGR2RGB).astype(np.float32)

        weight = heatmap_resized[..., np.newaxis] * alpha
        overlaid = heatmap_rgb * weight + orig_rgb * (1.0 - weight)
        overlaid_uint8 = np.clip(overlaid, 0, 255).astype(np.uint8)

        out_name = output_filename or f"gradcam_{image_path.stem}.jpg"
        out_path = OUTPUT_DIR / out_name
        cv2.imwrite(str(out_path), cv2.cvtColor(overlaid_uint8, cv2.COLOR_RGB2BGR))

        return {
            "heatmap_path": str(out_path),
            "filename": out_name,
            "url": f"/outputs/{out_name}",
            "target_class": classes[target_class_index],
            "target_layer": "efficientnet_b0.features[-1]",
        }
    finally:
        handle.remove()
