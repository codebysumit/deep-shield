"""Entry point for the DeepShield Image & Voice Deepfake Detection Gradio app."""

import argparse
from getpass import getpass
import os

from config import ASSET_DIR, DEFAULT_HOST, DEFAULT_PORT, DEVICE
from detectors import analyze_image, analyze_voice
from models import get_image_transform, load_image_model, load_voice_model
from ui import build_app


def start_ngrok(port):
    """Open an optional ngrok tunnel using NGROK_TOKEN env var or prompt."""
    from pyngrok import ngrok

    token = os.getenv("NGROK_TOKEN") or getpass("ngrok auth token: ")
    ngrok.kill()
    ngrok.set_auth_token(token)
    tunnel = ngrok.connect(port)
    print("Public URL:", tunnel.public_url)
    return tunnel


def parse_args():
    parser = argparse.ArgumentParser(description="Run the DeepShield Gradio web app.")
    parser.add_argument("--host", default=DEFAULT_HOST, help="Server bind address.")
    parser.add_argument("--port", type=int, default=DEFAULT_PORT, help="Server port.")
    parser.add_argument("--share", action="store_true", help="Create a Gradio share link.")
    parser.add_argument("--ngrok", action="store_true", help="Expose port via ngrok.")
    parser.add_argument("--debug", action="store_true", help="Enable Gradio debug mode.")
    return parser.parse_args()


def main():
    args = parse_args()
    print(f"Using device: {DEVICE}")

    # Load models and preprocessing
    image_model = load_image_model(device=DEVICE)
    image_transform = get_image_transform()
    print("Image model ready")

    voice_model, ckpt = load_voice_model(device=DEVICE)
    print(
        f"Voice model ready. Epoch {ckpt.get('epoch')} | "
        f"val_acc {ckpt.get('best_val_acc')}"
    )

    # Bind loaded models into Gradio callbacks
    def handle_image(image):
        return analyze_image(image, image_model, image_transform, DEVICE)

    def handle_voice(audio_path):
        return analyze_voice(audio_path, voice_model, DEVICE)

    demo, launch_style = build_app(handle_image, handle_voice)

    if args.ngrok:
        start_ngrok(args.port)

    demo.launch(
        server_name=args.host,
        server_port=args.port,
        share=args.share,
        debug=args.debug,
        allowed_paths=[ASSET_DIR],
        **launch_style,
    )


if __name__ == "__main__":
    main()
