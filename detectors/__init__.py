"""Inference and plotting pipelines for image and voice detection."""

from .image_detector import analyze_image, image_plot
from .voice_detector import (
    analyze_voice,
    load_chunk,
    predict_chunks,
    split_with_ffmpeg,
    voice_plot,
    voice_spectrogram,
)

__all__ = [
    "analyze_image",
    "image_plot",
    "analyze_voice",
    "load_chunk",
    "predict_chunks",
    "split_with_ffmpeg",
    "voice_plot",
    "voice_spectrogram",
]
