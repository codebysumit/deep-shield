# DeepShield: Image & Voice Deepfake Detection

Modular Gradio web application converted from `DeepShield_Gradio_App (3).ipynb` (Major Project, Behala Government Polytechnic — Team Phoenix Reborn, Mentor: Dr. Sudipta Kr. Ghosal).

It provides two deep-learning detectors behind a clean multi-page UI:

- **AI vs Real Image Detector** (`EfficientNetV2-S`, 384×384 input, 2 classes)
- **Voice Clone Detector** (`facebook/wav2vec2-base` + `ResNet-1D` head, 16 kHz audio split into 4-second chunks)

---

## Project Structure

```text
GradioApp/
├── main.py                      # Entry point: loads models, builds UI, launches server
├── config.py                    # Central configuration (paths, model/audio params, colors)
├── requirements.txt             # Python dependencies
├── README.md                    # Documentation
├── models/
│   ├── __init__.py
│   ├── image_model.py           # EfficientNetV2-S loader & Albumentations transform
│   └── voice_model.py           # ResBlock1D, ResNet1DHead, Wav2Vec2ResNetDetector & loader
├── detectors/
│   ├── __init__.py
│   ├── image_detector.py        # analyze_image() & probability bar chart
│   └── voice_detector.py        # ffmpeg chunking, audio normalization, inference & plots
└── ui/
    ├── __init__.py
    ├── icons.py                 # SVG icon definitions, generator & file helpers
    ├── components.py            # Verdict card, meter bar, empty state & page header HTML
    ├── theme.py                 # DeepShieldTheme, APP_CSS & Matplotlib plot styling
    └── pages.py                 # Home, Image Detector & Voice Detector Gradio routes
```

---

## Module Guide

| File | Responsibility |
| --- | --- |
| `config.py` | Holds device selection (`cuda` / `cpu`), model names, weight paths (overridable via environment variables), audio chunking constants, asset folder, color palette, and default host/port. |
| `models/image_model.py` | `get_image_transform()` builds the resize + ImageNet normalization + `ToTensorV2` pipeline. `load_image_model()` instantiates `tf_efficientnetv2_s.in21k_ft_in1k` via `timm` and loads `best_model.pth`. |
| `models/voice_model.py` | Defines `ResBlock1D`, `ResNet1DHead`, and `Wav2Vec2ResNetDetector`. `load_voice_model()` restores `checkpoint_best.pt` (`model_state_dict`). |
| `detectors/image_detector.py` | `analyze_image()` runs inference on a PIL image and returns the HTML verdict card and Matplotlib bar chart (`image_plot()`). |
| `detectors/voice_detector.py` | `split_with_ffmpeg()` converts audio to mono 16 kHz WAV chunks. `load_chunk()` pads/crops and z-normalizes each chunk. `predict_chunks()` scores chunks in batches. `voice_plot()` renders the waveform, chunk bars, and donut summary. `voice_spectrogram()` plots the STFT spectrogram with a verdict strip. `analyze_voice()` ties the full pipeline together and returns `(summary_html, plot, spectrogram, table)`. |
| `ui/icons.py` | Writes crisp SVG icons into `assets/icons/` (default, `_light`, and `_ink` variants) and provides `icon()` (inline SVG) and `icon_file()` (button icon path). |
| `ui/components.py` | Pure HTML helpers: `meter()`, `verdict_card()`, `empty_card()`, and `page_head()`. |
| `ui/theme.py` | Defines `DeepShieldTheme` (light/dark mode), `APP_CSS`, and `apply_plot_style()`. |
| `ui/pages.py` | Builds the Gradio `Blocks` app with three routes: home (`/`), `image-detector`, and `voice-detector`. Handles old and new Gradio `theme`/`css` API placement via `get_style_kwargs()`. |
| `main.py` | Parses CLI flags, loads both models once, binds detector callbacks, optionally opens an `ngrok` tunnel, and launches the Gradio server. |

---

## Setup

### 1. Prerequisites

- Python 3.10+
- **FFmpeg** installed and available on your system `PATH` (required by the voice detector to decode and chunk audio).
  - Verify with: `ffmpeg -version`
- Model weight files placed in a `weights/` folder (or point to them via environment variables):
  - `weights/best_model.pth` (image detector)
  - `weights/checkpoint_best.pt` (voice detector)

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## Running the App

```bash
python main.py
```

By default the app listens on `http://127.0.0.1:7860`.

### CLI Options

| Flag | Default | Description |
| --- | --- | --- |
| `--host` | `127.0.0.1` | Server bind address (override with `HOST` env var). |
| `--port` | `7860` | Server port (override with `PORT` env var). |
| `--share` | `False` | Create a temporary public Gradio share URL. |
| `--ngrok` | `False` | Expose the local port through `ngrok`. |
| `--debug` | `False` | Enable Gradio debug mode. |

### Environment Variables

| Variable | Default | Description |
| --- | --- | --- |
| `IMG_MODEL_PATH` | `weights/best_model.pth` | Path to the EfficientNetV2-S weights. |
| `VOICE_CKPT_PATH` | `weights/checkpoint_best.pt` | Path to the Wav2Vec2 + ResNet-1D checkpoint. |
| `ASSET_DIR` | `assets` | Directory where SVG icons are generated and served from. |
| `NGROK_TOKEN` | *(unset)* | Auth token used when launching with `--ngrok` (prompts if unset). |
| `HOST` | `127.0.0.1` | Default host address. |
| `PORT` | `7860` | Default server port. |

#### Example (Windows PowerShell)

```powershell
$env:IMG_MODEL_PATH = "C:\path\to\best_model.pth"
$env:VOICE_CKPT_PATH = "C:\path\to\checkpoint_best.pt"
python main.py --port 7860
```

#### Example (Google Colab)

```bash
IMG_MODEL_PATH=/content/drive/MyDrive/ai_vs_real/best_model.pth \
VOICE_CKPT_PATH=/content/drive/MyDrive/SIH26104/weights/checkpoint_best.pt \
NGROK_TOKEN=your_token_here \
python main.py --ngrok --debug
```

---

## Disclaimer

DeepShield outputs probability estimates as supporting evidence only, not definitive forensic proof. For suspected cyber fraud, consult a forensic expert or report at `cybercrime.gov.in` (India Helpline: **1930**).
