"""Image deepfake detector model loader and preprocessing pipeline."""

import os
import timm
import torch
import albumentations as albu
from albumentations.pytorch import ToTensorV2

from config import (
    DEVICE,
    IMG_MEAN,
    IMG_MODEL_NAME,
    IMG_MODEL_PATH,
    IMG_SIZE,
    IMG_STD,
)


def get_image_transform(img_size=IMG_SIZE, mean=IMG_MEAN, std=IMG_STD):
    """Build the Albumentations preprocessing pipeline for inference."""
    return albu.Compose([
        albu.Resize(img_size, img_size),
        albu.Normalize(mean=mean, std=std),
        ToTensorV2(),
    ])


def load_image_model(
    model_path=IMG_MODEL_PATH,
    model_name=IMG_MODEL_NAME,
    device=DEVICE,
):
    """Create the EfficientNetV2-S classifier and load trained weights."""
    if not os.path.exists(model_path):
        raise FileNotFoundError(
            f"Image model weights not found at '{model_path}'. "
            "Place best_model.pth there or set IMG_MODEL_PATH."
        )

    model = timm.create_model(model_name, pretrained=False, num_classes=2)
    state_dict = torch.load(model_path, map_location=device, weights_only=True)
    model.load_state_dict(state_dict)
    model = model.to(device).eval()
    return model
