"""Voice clone detection pipeline: ffmpeg chunking, inference, and plots."""

import glob
import os
import shutil
import subprocess
import tempfile

import numpy as np
import pandas as pd
import soundfile as sf
import librosa
import torch
import torch.nn.functional as F
import gradio as gr
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D
from matplotlib.patches import Patch, Rectangle

from config import (
    CHUNK_SECONDS,
    CLONE_COLOR,
    HUMAN_COLOR,
    INK_COLOR,
    MIN_LAST_CHUNK_SEC,
    NUM_SAMPLES,
    PAPER_COLOR,
    SAMPLE_RATE,
    SPOOF_LABEL,
    VOICE_BATCH_SIZE,
)
from ui.components import empty_card, verdict_card


def split_with_ffmpeg(audio_path, out_dir):
    """Convert audio to mono 16 kHz PCM WAV and split into fixed-length chunks."""
    cmd = [
        "ffmpeg", "-y", "-loglevel", "error", "-i", audio_path,
        "-vn", "-ac", "1", "-ar", str(SAMPLE_RATE), "-c:a", "pcm_s16le",
        "-f", "segment", "-segment_time", str(CHUNK_SECONDS),
        "-reset_timestamps", "1", os.path.join(out_dir, "chunk_%04d.wav"),
    ]
    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        raise gr.Error("ffmpeg failed: " + result.stderr[:300])
    return sorted(glob.glob(os.path.join(out_dir, "chunk_*.wav")))


def load_chunk(path):
    """Read, pad/crop, and normalize one audio chunk for Wav2Vec2 inference."""
    wav, _ = sf.read(path, dtype="float32", always_2d=False)
    if wav.ndim > 1:
        wav = wav.mean(axis=1)
    duration = len(wav) / SAMPLE_RATE
    raw = wav[:NUM_SAMPLES].copy()
    if len(wav) >= NUM_SAMPLES:
        wav = wav[:NUM_SAMPLES]
    else:
        wav = np.tile(wav, int(np.ceil(NUM_SAMPLES / max(1, len(wav)))))[:NUM_SAMPLES]
    wav = (wav - wav.mean()) / np.sqrt(wav.var() + 1e-7)
    return wav.astype(np.float32), duration, raw


@torch.no_grad()
def predict_chunks(waves, model, device, batch_size=VOICE_BATCH_SIZE):
    """Predict clone probability (%) for each preprocessed waveform chunk."""
    probs = []
    for i in range(0, len(waves), batch_size):
        batch = torch.tensor(np.stack(waves[i:i + batch_size])).to(device)
        p = F.softmax(model(batch), dim=1)[:, SPOOF_LABEL]
        probs.extend(p.cpu().numpy().tolist())
    return np.array(probs) * 100.0


def voice_plot(clone_pct, starts, ends, avg_clone, raw_audio):
    """Generate the waveform, per-chunk bar chart, and overall donut summary."""
    n = len(clone_pct)
    avg_real = 100.0 - avg_clone
    is_clone = avg_clone >= 50
    colors = [CLONE_COLOR if p >= 50 else HUMAN_COLOR for p in clone_pct]

    with plt.rc_context({
        "font.size": 10,
        "axes.titlesize": 12,
        "axes.titleweight": "bold",
        "axes.labelsize": 10,
        "xtick.labelsize": 9,
        "ytick.labelsize": 9,
    }):
        fig = plt.figure(figsize=(14, 7.5), layout="constrained")
        gs = fig.add_gridspec(2, 2, width_ratios=[3.2, 1], height_ratios=[1, 1.5])
        ax_w = fig.add_subplot(gs[0, 0])
        ax_b = fig.add_subplot(gs[1, 0])
        ax_d = fig.add_subplot(gs[:, 1])

        step = max(1, len(raw_audio) // 20000)
        t = np.arange(0, len(raw_audio), step) / SAMPLE_RATE
        ax_w.plot(t, raw_audio[::step], color=INK_COLOR, linewidth=0.5)
        for s, e, c in zip(starts, ends, colors):
            ax_w.axvspan(s, e, color=c, alpha=0.22, linewidth=0)
            if n <= 20:
                ax_w.axvline(s, color="gray", linewidth=0.5, linestyle=":")
        ax_w.set_xlim(0, ends[-1])
        ax_w.set_title("Waveform (background color = chunk result)")
        ax_w.set_xlabel("Time (seconds)")
        ax_w.set_ylabel("Amplitude")

        x = np.arange(n)
        ax_b.axhspan(50, 100, color=CLONE_COLOR, alpha=0.07, linewidth=0)
        ax_b.axhspan(0, 50, color=HUMAN_COLOR, alpha=0.07, linewidth=0)
        ax_b.bar(x, clone_pct, color=colors, edgecolor=PAPER_COLOR, width=0.8, zorder=3)
        ax_b.axhline(50, color="gray", linestyle="--", linewidth=1.1, zorder=4)
        ax_b.axhline(avg_clone, color=INK_COLOR, linestyle="-.", linewidth=1.8, zorder=4)
        if n <= 20:
            for xi, p in zip(x, clone_pct):
                ax_b.text(
                    xi, p + 1.5, f"{p:.0f}%",
                    ha="center", va="bottom",
                    fontsize=8, fontweight="bold", zorder=5,
                )
        tick_step = max(1, int(np.ceil(n / 12)))
        ax_b.set_xticks(x[::tick_step])
        ax_b.set_xticklabels([f"{starts[i]:.0f}s" for i in x[::tick_step]])
        ax_b.set_yticks(range(0, 101, 20))
        ax_b.set_ylim(0, 128)
        ax_b.set_xlim(-0.7, n - 0.3)
        ax_b.set_xlabel("Chunk start time")
        ax_b.set_ylabel("Clone probability (%)")
        ax_b.set_title("Clone probability of each chunk")
        legend_items = [
            Patch(color=CLONE_COLOR, label="Clone chunk"),
            Patch(color=HUMAN_COLOR, label="Human chunk"),
            Line2D([0], [0], color="gray", linestyle="--", label="50% line"),
            Line2D([0], [0], color=INK_COLOR, linestyle="-.", label=f"Average {avg_clone:.1f}%"),
        ]
        ax_b.legend(
            handles=legend_items, loc="upper center", ncol=4,
            fontsize=8.5, frameon=False, borderaxespad=0.3,
        )

        ax_d.pie(
            [avg_real, avg_clone],
            colors=[HUMAN_COLOR, CLONE_COLOR],
            startangle=90,
            counterclock=False,
            wedgeprops=dict(width=0.35, edgecolor=PAPER_COLOR, linewidth=2),
        )
        ax_d.text(
            0, 0.08, "CLONE" if is_clone else "HUMAN",
            ha="center", va="center", fontsize=13, fontweight="bold",
            color=CLONE_COLOR if is_clone else HUMAN_COLOR,
        )
        ax_d.text(
            0, -0.17, f"{max(avg_clone, avg_real):.1f}%",
            ha="center", va="center", fontsize=11,
        )
        ax_d.set_title("Average result")
        ax_d.legend(
            handles=[
                Patch(color=HUMAN_COLOR, label=f"Human {avg_real:.1f}%"),
                Patch(color=CLONE_COLOR, label=f"Clone {avg_clone:.1f}%"),
            ],
            loc="upper center", bbox_to_anchor=(0.5, 0.0),
            fontsize=10, frameon=False,
        )

        fig.suptitle("Voice Clone Analysis", fontsize=14, fontweight="bold")
    plt.close(fig)
    return fig


def voice_spectrogram(raw_audio, starts, ends, clone_pct):
    """Generate an STFT spectrogram with chunk verdict strip along the top."""
    duration = len(raw_audio) / SAMPLE_RATE
    spec = np.abs(librosa.stft(raw_audio, n_fft=512, hop_length=160))
    spec_db = librosa.amplitude_to_db(spec, ref=np.max)

    with plt.rc_context({
        "font.size": 10,
        "axes.titlesize": 12,
        "axes.titleweight": "bold",
        "axes.labelsize": 10,
        "xtick.labelsize": 9,
        "ytick.labelsize": 9,
    }):
        fig, ax = plt.subplots(figsize=(14, 4.5), layout="constrained")
        im = ax.imshow(
            spec_db, origin="lower", aspect="auto", cmap="magma",
            extent=[0, duration, 0, SAMPLE_RATE / 2], vmin=-80, vmax=0,
        )
        for s, e, p in zip(starts, ends, clone_pct):
            ax.add_patch(Rectangle(
                (s, 8100), e - s, 380,
                color=CLONE_COLOR if p >= 50 else HUMAN_COLOR, linewidth=0,
            ))
            if len(starts) <= 20:
                ax.axvline(s, color="white", linewidth=0.5, linestyle=":", alpha=0.7)
        ax.set_ylim(0, 8500)
        ax.set_xlim(0, duration)
        ax.set_yticks(range(0, 8001, 2000))
        ax.set_xlabel("Time (seconds)")
        ax.set_ylabel("Frequency (Hz)")
        ax.set_title("Spectrogram (top strip: green = human chunk, red = clone chunk)")
        fig.colorbar(im, ax=ax, pad=0.01, label="Loudness (dB)")
    plt.close(fig)
    return fig


def analyze_voice(audio_path, model, device):
    """Run voice clone detection and return (summary_html, plot, spectrogram, table)."""
    if audio_path is None:
        return empty_card("Add a recording to see the analysis.", "mic"), None, None, None

    work_dir = tempfile.mkdtemp()
    try:
        chunk_files = split_with_ffmpeg(audio_path, work_dir)
        if not chunk_files:
            raise gr.Error("No audio found in this file.")

        waves, durations, raws = [], [], []
        for path in chunk_files:
            w, d, r = load_chunk(path)
            waves.append(w)
            durations.append(d)
            raws.append(r)

        # Skip a tiny leftover piece at the end
        if len(waves) > 1 and durations[-1] < MIN_LAST_CHUNK_SEC:
            waves, durations, raws = waves[:-1], durations[:-1], raws[:-1]

        clone_pct = predict_chunks(waves, model, device)
        starts = [i * CHUNK_SECONDS for i in range(len(waves))]
        ends = [s + d for s, d in zip(starts, durations)]

        avg_clone = float(clone_pct.mean())
        avg_real = 100.0 - avg_clone
        n_clone = int((clone_pct >= 50).sum())
        n_real = len(clone_pct) - n_clone
        is_clone = avg_clone >= 50

        summary = verdict_card(
            kind="clone" if is_clone else "human",
            headline="Likely a cloned voice" if is_clone else "Likely a human voice",
            note=f"Averaged over {CHUNK_SECONDS}-second chunks. A probability, not final proof.",
            meters=[("Human", avg_real, "human"), ("Clone", avg_clone, "clone")],
            stats=[
                ("Chunks", len(clone_pct)),
                ("Clone chunks", n_clone),
                ("Human chunks", n_real),
                ("Length", f"{sum(durations):.1f} s"),
            ],
        )

        table = pd.DataFrame({
            "Chunk": range(1, len(clone_pct) + 1),
            "Start (s)": [round(s, 1) for s in starts],
            "End (s)": [round(e, 1) for e in ends],
            "Clone %": clone_pct.round(2),
            "Real %": (100 - clone_pct).round(2),
            "Result": ["CLONE" if p >= 50 else "HUMAN" for p in clone_pct],
        })

        raw_all = np.concatenate(raws)
        fig = voice_plot(clone_pct, starts, ends, avg_clone, raw_all)
        spec_fig = voice_spectrogram(raw_all, starts, ends, clone_pct)
        return summary, fig, spec_fig, table
    finally:
        shutil.rmtree(work_dir, ignore_errors=True)
