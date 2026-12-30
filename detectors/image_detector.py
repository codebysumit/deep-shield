"""Image deepfake inference and probability plotting."""

import numpy as np
import torch
import gradio as gr
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from config import CLONE_COLOR, HUMAN_COLOR, IMG_LABELS
from ui.components import verdict_card


def image_plot(probs):
    """Create a bar chart of AI-generated vs Real probabilities."""
    fig, ax = plt.subplots(figsize=(5.4, 3.2))
    bars = ax.bar(IMG_LABELS, probs * 100, color=[CLONE_COLOR, HUMAN_COLOR], width=0.5)
    ax.set_ylim(0, 112)
    ax.set_ylabel("Probability (%)")
    ax.set_title("Class probabilities", loc="left", fontweight="bold")
    for bar, p in zip(bars, probs):
        ax.text(
            bar.get_x() + bar.get_width() / 2,
            p * 100 + 2,
            f"{p:.1%}",
            ha="center",
            fontweight="bold",
        )
    fig.tight_layout()
    plt.close(fig)
    return fig


def analyze_image(image, model, transform, device):
    """Run image classification and return (verdict_html, plot_figure)."""
    if image is None:
        raise gr.Error("Please upload an image first.")

    arr = np.array(image.convert("RGB"))
    tensor = transform(image=arr)["image"].unsqueeze(0).to(device)
    with torch.no_grad():
        probs = torch.softmax(model(tensor).float(), dim=1)[0].cpu().numpy()

    p_ai, p_real = float(probs[0]) * 100, float(probs[1]) * 100
    flagged = p_ai >= 50
    w, h = image.size
    card = verdict_card(
        kind="clone" if flagged else "human",
        headline="Likely AI-generated" if flagged else "Likely a real photograph",
        note="A probability, not final proof. Serious cases should go to a forensic expert.",
        meters=[("AI-generated", p_ai, "clone"), ("Real", p_real, "human")],
        stats=[("Confidence", f"{max(p_ai, p_real):.1f}%"), ("Resolution", f"{w} x {h}")],
    )
    return card, image_plot(probs)
