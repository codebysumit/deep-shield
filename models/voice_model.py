"""Voice clone detector architecture (Wav2Vec2 + ResNet-1D) and loader."""

import os
import torch
import torch.nn as nn
import torch.nn.functional as F
from transformers import Wav2Vec2Model

from config import DEVICE, VOICE_CKPT_PATH, W2V_NAME


class ResBlock1D(nn.Module):
    """Basic 1D residual block with optional projection downsample."""

    def __init__(self, in_ch, out_ch, stride=1):
        super().__init__()
        self.conv1 = nn.Conv1d(in_ch, out_ch, 3, stride=stride, padding=1, bias=False)
        self.bn1 = nn.BatchNorm1d(out_ch)
        self.conv2 = nn.Conv1d(out_ch, out_ch, 3, stride=1, padding=1, bias=False)
        self.bn2 = nn.BatchNorm1d(out_ch)
        self.relu = nn.ReLU(inplace=True)
        self.downsample = None
        if stride != 1 or in_ch != out_ch:
            self.downsample = nn.Sequential(
                nn.Conv1d(in_ch, out_ch, 1, stride=stride, bias=False),
                nn.BatchNorm1d(out_ch),
            )

    def forward(self, x):
        identity = x
        out = self.relu(self.bn1(self.conv1(x)))
        out = self.bn2(self.conv2(out))
        if self.downsample is not None:
            identity = self.downsample(identity)
        return self.relu(out + identity)


class ResNet1DHead(nn.Module):
    """1D ResNet classification head over Wav2Vec2 frame representations."""

    def __init__(self, in_dim, base_channels=128, num_blocks=(1, 1, 1)):
        super().__init__()
        self.input_proj = nn.Sequential(
            nn.Conv1d(in_dim, base_channels, 1),
            nn.BatchNorm1d(base_channels),
            nn.ReLU(inplace=True),
        )
        channels = base_channels
        stages = []
        for i, n_blocks in enumerate(num_blocks):
            out_channels = channels * 2 if i > 0 else channels
            stride = 2 if i > 0 else 1
            stages.append(ResBlock1D(channels, out_channels, stride=stride))
            for _ in range(n_blocks - 1):
                stages.append(ResBlock1D(out_channels, out_channels, stride=1))
            channels = out_channels
        self.stages = nn.Sequential(*stages)
        self.classifier = nn.Sequential(
            nn.Linear(channels, 64),
            nn.BatchNorm1d(64),
            nn.ReLU(inplace=True),
            nn.Dropout(0.3),
            nn.Linear(64, 2),
        )

    def forward(self, x):
        x = x.transpose(1, 2)
        x = self.input_proj(x)
        x = self.stages(x)
        x = F.adaptive_avg_pool1d(x, 1).squeeze(-1)
        return self.classifier(x)


class Wav2Vec2ResNetDetector(nn.Module):
    """End-to-end voice spoof detector combining Wav2Vec2 and ResNet1DHead."""

    def __init__(self, model_name=W2V_NAME):
        super().__init__()
        self.wav2vec2 = Wav2Vec2Model.from_pretrained(model_name)
        self.head = ResNet1DHead(in_dim=self.wav2vec2.config.hidden_size)

    def forward(self, input_values):
        return self.head(self.wav2vec2(input_values).last_hidden_state)


def load_voice_model(
    ckpt_path=VOICE_CKPT_PATH,
    model_name=W2V_NAME,
    device=DEVICE,
):
    """Instantiate Wav2Vec2ResNetDetector and restore checkpoint weights."""
    if not os.path.exists(ckpt_path):
        raise FileNotFoundError(
            f"Voice model checkpoint not found at '{ckpt_path}'. "
            "Place checkpoint_best.pt there or set VOICE_CKPT_PATH."
        )

    ckpt = torch.load(ckpt_path, map_location=device, weights_only=False)
    model = Wav2Vec2ResNetDetector(model_name=model_name).to(device)
    model.load_state_dict(ckpt["model_state_dict"])
    model.eval()
    return model, ckpt
