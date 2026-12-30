"""Central configuration for the DeepShield Gradio application."""

import os
import torch

# Device selection
DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")

# Image model settings
IMG_MODEL_NAME = "tf_efficientnetv2_s.in21k_ft_in1k"
IMG_MODEL_PATH = os.getenv(
    "IMG_MODEL_PATH",
    os.path.join("weights", "best_model.pth"),
)
IMG_SIZE = 384
IMG_LABELS = ["AI-generated", "Real"]
IMG_MEAN = (0.485, 0.456, 0.406)
IMG_STD = (0.229, 0.224, 0.225)

# Voice model settings
VOICE_CKPT_PATH = os.getenv(
    "VOICE_CKPT_PATH",
    os.path.join("weights", "checkpoint_best.pt"),
)
W2V_NAME = "facebook/wav2vec2-base"
SAMPLE_RATE = 16000
CHUNK_SECONDS = 4
NUM_SAMPLES = SAMPLE_RATE * CHUNK_SECONDS
SPOOF_LABEL = 1
MIN_LAST_CHUNK_SEC = 1.0
VOICE_BATCH_SIZE = 8

# Assets & visual palette
ASSET_DIR = os.getenv("ASSET_DIR", "assets")
CLONE_COLOR = "#c0392b"
HUMAN_COLOR = "#1f8a5b"
INK_COLOR = "#0f172a"
PAPER_COLOR = "#ffffff"

# Server settings
DEFAULT_PORT = int(os.getenv("PORT", "7860"))
DEFAULT_HOST = os.getenv("HOST", "127.0.0.1")
