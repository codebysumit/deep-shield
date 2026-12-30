"""Gradio theme, custom CSS, and Matplotlib plot styling."""

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from gradio.themes.base import Base
from gradio.themes.utils import colors, fonts, sizes

from config import INK_COLOR, PAPER_COLOR


def apply_plot_style():
    """Apply consistent light-surface styling to all Matplotlib figures."""
    plt.rcParams.update({
        "figure.facecolor": PAPER_COLOR,
        "axes.facecolor": PAPER_COLOR,
        "savefig.facecolor": PAPER_COLOR,
        "axes.edgecolor": "#94a3b8",
        "axes.labelcolor": INK_COLOR,
        "text.color": INK_COLOR,
        "xtick.color": "#475569",
        "ytick.color": "#475569",
        "axes.spines.top": False,
        "axes.spines.right": False,
    })


class DeepShieldTheme(Base):
    """Custom Gradio theme supporting light and dark modes."""

    def __init__(self):
        super().__init__(
            primary_hue=colors.blue,
            secondary_hue=colors.emerald,
            neutral_hue=colors.slate,
            radius_size=sizes.radius_md,
            text_size=sizes.text_md,
            font=(
                fonts.GoogleFont("Inter", weights=(400, 500, 600, 700)),
                "ui-sans-serif",
                "system-ui",
                "sans-serif",
            ),
            font_mono=(
                fonts.GoogleFont("JetBrains Mono", weights=(400, 500)),
                "ui-monospace",
                "Consolas",
                "monospace",
            ),
        )
        self.name = "deepshield"
        super().set(
            body_background_fill="*neutral_50",
            body_background_fill_dark="#0b1120",
            body_text_color="*neutral_900",
            body_text_color_dark="#e5e7eb",
            body_text_color_subdued="*neutral_600",
            body_text_color_subdued_dark="#94a3b8",
            background_fill_primary="#ffffff",
            background_fill_primary_dark="#111827",
            background_fill_secondary="*neutral_100",
            background_fill_secondary_dark="#0f172a",
            border_color_primary="*neutral_200",
            border_color_primary_dark="#243044",
            block_background_fill="#ffffff",
            block_background_fill_dark="#111827",
            block_border_width="1px",
            block_border_color="*neutral_200",
            block_border_color_dark="#243044",
            block_radius="12px",
            block_shadow="0 1px 2px rgba(15, 23, 42, .04)",
            block_shadow_dark="none",
            block_label_background_fill="*neutral_100",
            block_label_background_fill_dark="#0f172a",
            block_label_text_color="*neutral_700",
            block_label_text_color_dark="#cbd5e1",
            block_label_text_weight="600",
            block_title_text_color="*neutral_800",
            block_title_text_color_dark="#e2e8f0",
            block_title_text_weight="600",
            input_background_fill="*neutral_50",
            input_background_fill_dark="#0b1120",
            input_border_color="*neutral_300",
            input_border_color_dark="#334155",
            input_border_color_focus="*primary_500",
            input_border_color_focus_dark="*primary_400",
            input_shadow_focus="0 0 0 3px #3b82f633",
            input_shadow_focus_dark="0 0 0 3px #60a5fa33",
            button_large_radius="10px",
            button_large_padding="14px 26px",
            button_large_text_weight="600",
            button_primary_background_fill="*primary_700",
            button_primary_background_fill_hover="*primary_800",
            button_primary_background_fill_dark="*primary_600",
            button_primary_background_fill_hover_dark="*primary_500",
            button_primary_text_color="#ffffff",
            button_primary_text_color_dark="#ffffff",
            button_primary_border_color="*primary_800",
            button_primary_border_color_dark="*primary_700",
            button_primary_shadow="0 1px 2px rgba(15, 23, 42, .15)",
            button_primary_shadow_hover="0 4px 12px rgba(29, 78, 216, .25)",
            button_secondary_background_fill="transparent",
            button_secondary_background_fill_hover="*neutral_100",
            button_secondary_background_fill_dark="transparent",
            button_secondary_background_fill_hover_dark="#1e293b",
            button_secondary_text_color="*neutral_800",
            button_secondary_text_color_dark="#e2e8f0",
            button_secondary_border_color="*neutral_300",
            button_secondary_border_color_dark="#334155",
            table_border_color="*neutral_200",
            table_border_color_dark="#243044",
            table_even_background_fill="#ffffff",
            table_even_background_fill_dark="#111827",
            table_odd_background_fill="*neutral_50",
            table_odd_background_fill_dark="#0f172a",
            link_text_color="*primary_700",
            link_text_color_dark="*primary_300",
        )


APP_CSS = """
:root {
  --pv-clone: #c0392b; --pv-clone-soft: #fde8e6;
  --pv-human: #1f8a5b; --pv-human-soft: #dcf5ea;
  --pv-brand: #1d4ed8; --pv-brand-soft: #e0e9ff;
  --pv-ink: #0f172a;   --pv-muted: #475569;
  --pv-line: #e2e8f0;  --pv-card: #ffffff;
}
.dark {
  --pv-clone: #f08a7e; --pv-clone-soft: #3a1a17;
  --pv-human: #6fd0a3; --pv-human-soft: #12301f;
  --pv-brand: #7aa2ff; --pv-brand-soft: #1b2a52;
  --pv-ink: #e5e7eb;   --pv-muted: #94a3b8;
  --pv-line: #243044;  --pv-card: #111827;
}

.gradio-container { max-width: 1120px !important; margin-inline: auto !important; }
footer { display: none !important; }

/* brand bar */
.pv .pv-brand { display: flex; align-items: center; gap: 12px; padding: 22px 0; border-bottom: 1px solid var(--pv-line); }
.pv .pv-brand-mark { width: 40px; height: 40px; border-radius: 10px; display: grid; place-items: center; background: var(--pv-brand); color: #fff; }
.pv .pv-brand-name { font-size: 1.3rem; font-weight: 700; letter-spacing: -.01em; color: var(--pv-ink); }

/* home hero */
.pv .pv-hero { padding: 48px 0 32px; max-width: 780px; }
.pv .pv-eyebrow {
  display: inline-block; padding: 6px 14px; font-size: 12px; font-weight: 600;
  letter-spacing: .1em; text-transform: uppercase; color: var(--pv-brand);
  background: var(--pv-brand-soft); border-radius: 999px;
}
.pv .pv-hero h1 {
  font-weight: 700; color: var(--pv-ink); border: 0;
  font-size: clamp(2rem, 4.6vw, 3.2rem); line-height: 1.1; letter-spacing: -.025em;
  margin: 20px 0 16px;
}
.pv .pv-lede { font-size: 1.08rem; line-height: 1.65; color: var(--pv-muted); max-width: 62ch; margin: 0; }

/* tool cards */
.pv .pv-grid { display: grid; grid-template-columns: 1fr 1fr; gap: 22px; margin: 8px 0 44px; }
.pv a.pv-card {
  display: flex; flex-direction: column; gap: 14px; padding: 28px;
  color: var(--pv-ink); text-decoration: none;
  background: var(--pv-card); border: 1px solid var(--pv-line); border-radius: 16px;
  transition: transform .18s ease, box-shadow .18s ease, border-color .18s ease;
}
.pv a.pv-card.pv-image { --pv-accent: var(--pv-brand); }
.pv a.pv-card.pv-voice { --pv-accent: var(--pv-brand); }
.pv a.pv-card:hover { transform: translateY(-3px); border-color: var(--pv-accent); box-shadow: 0 10px 28px rgba(15, 23, 42, .10); }
.pv .pv-card h2 { font-weight: 700; font-size: 1.4rem; line-height: 1.2; margin: 4px 0 0; color: var(--pv-ink); border: 0; }
.pv .pv-card p { margin: 0; color: var(--pv-muted); line-height: 1.55; }
.pv .pv-card .pv-out { font-size: .9rem; }
.pv .pv-card .pv-out b { color: var(--pv-ink); font-weight: 600; }
.pv .pv-tags { display: flex; flex-wrap: wrap; gap: 8px; }
.pv .pv-tag, .pv .pv-chip {
  font-family: ui-monospace, 'JetBrains Mono', Consolas, monospace; font-size: 12px;
  padding: 4px 10px; color: var(--pv-muted); border: 1px solid var(--pv-line); border-radius: 6px;
}
.pv .pv-cta {
  display: flex; align-items: center; justify-content: space-between;
  margin-top: 6px; padding-top: 16px; border-top: 1px solid var(--pv-line);
  font-weight: 600; color: var(--pv-accent);
}
.pv .pv-cta svg { transition: transform .18s ease; }
.pv a.pv-card:hover .pv-cta svg { transform: translateX(4px); }

/* icon tiles */
.pv .pv-tile { width: 48px; height: 48px; border-radius: 12px; display: grid; place-items: center; flex: none; }
.pv .pv-tile-clone { background: var(--pv-brand-soft); color: var(--pv-brand); }
.pv .pv-tile-human { background: var(--pv-brand-soft); color: var(--pv-brand); }

/* steps */
.pv .pv-steps { display: grid; grid-template-columns: repeat(3, 1fr); border-top: 1px solid var(--pv-line); padding-top: 26px; margin-bottom: 32px; }
.pv .pv-step { padding: 0 24px; border-left: 1px solid var(--pv-line); }
.pv .pv-step:first-child { padding-left: 0; border-left: 0; }
.pv .pv-step-no { font-family: ui-monospace, 'JetBrains Mono', Consolas, monospace; font-size: 12px; color: var(--pv-brand); letter-spacing: .1em; }
.pv .pv-step h4 { margin: 8px 0 6px; font-size: 1.02rem; color: var(--pv-ink); }
.pv .pv-step p { margin: 0; font-size: .92rem; line-height: 1.5; color: var(--pv-muted); }

/* disclaimer + footer */
.pv .pv-note {
  display: flex; gap: 12px; align-items: flex-start; padding: 14px 18px; margin-bottom: 28px;
  font-size: .92rem; line-height: 1.5; color: var(--pv-muted);
  background: var(--pv-brand-soft); border-radius: 12px;
}
.pv .pv-note svg { flex: none; margin-top: 2px; color: var(--pv-brand); }
.pv .pv-note b { color: var(--pv-ink); font-weight: 600; }
.pv .pv-foot {
  display: flex; flex-wrap: wrap; justify-content: space-between; gap: 8px 24px;
  padding: 18px 0 8px; border-top: 1px solid var(--pv-line); font-size: .85rem; color: var(--pv-muted);
}

/* tool page header */
.pv .pv-pagehead { padding: 22px 0 10px; }
.pv a.pv-back {
  display: inline-flex; align-items: center; gap: 8px; margin-bottom: 22px; padding: 6px 12px;
  font-size: 13px; font-weight: 600; color: var(--pv-muted); text-decoration: none;
  border: 1px solid var(--pv-line); border-radius: 8px; background: var(--pv-card);
}
.pv a.pv-back:hover { color: var(--pv-ink); border-color: var(--pv-muted); }
.pv .pv-pagehead-main { display: flex; gap: 18px; align-items: flex-start; }
.pv .pv-pagehead h1 { font-weight: 700; font-size: 1.9rem; line-height: 1.15; letter-spacing: -.02em; margin: 0 0 8px; color: var(--pv-ink); border: 0; }
.pv .pv-pagehead p { margin: 0 0 14px; color: var(--pv-muted); max-width: 64ch; line-height: 1.55; }
.pv .pv-chips { display: flex; flex-wrap: wrap; gap: 8px; }

/* verdict card */
.pv .pv-verdict {
  display: flex; flex-direction: column; gap: 22px; padding: 24px;
  background: var(--pv-card); border: 1px solid var(--pv-line);
  border-left: 6px solid var(--pv-accent); border-radius: 12px;
}
.pv .pv-verdict.pv-clone { --pv-accent: var(--pv-clone); --pv-soft: var(--pv-clone-soft); }
.pv .pv-verdict.pv-human { --pv-accent: var(--pv-human); --pv-soft: var(--pv-human-soft); }
.pv .pv-verdict-head { display: flex; gap: 16px; align-items: flex-start; }
.pv .pv-verdict-mark { width: 50px; height: 50px; border-radius: 12px; display: grid; place-items: center; flex: none; background: var(--pv-soft); color: var(--pv-accent); }
.pv .pv-kicker { font-size: 11px; font-weight: 600; letter-spacing: .14em; text-transform: uppercase; color: var(--pv-muted); }
.pv .pv-verdict h3 { font-weight: 700; font-size: 1.5rem; line-height: 1.2; margin: 2px 0 6px; color: var(--pv-ink); }
.pv .pv-verdict p { margin: 0; font-size: .9rem; line-height: 1.5; color: var(--pv-muted); }

.pv .pv-meters { display: flex; flex-direction: column; gap: 14px; }
.pv .pv-meter-head { display: flex; justify-content: space-between; margin-bottom: 6px; font-size: .92rem; color: var(--pv-ink); }
.pv .pv-meter-head b { font-family: ui-monospace, 'JetBrains Mono', Consolas, monospace; font-weight: 500; }
.pv .pv-meter-track { height: 10px; border-radius: 999px; background: var(--pv-line); overflow: hidden; }
.pv .pv-meter-fill { height: 100%; border-radius: 999px; transition: width .6s ease; }
.pv .pv-fill-clone { background: var(--pv-clone); }
.pv .pv-fill-human { background: var(--pv-human); }

.pv .pv-stats { display: grid; grid-template-columns: repeat(auto-fit, minmax(110px, 1fr)); gap: 12px; }
.pv .pv-stat { padding: 12px 14px; border: 1px solid var(--pv-line); border-radius: 10px; }
.pv .pv-stat span { display: block; font-size: 11px; letter-spacing: .08em; text-transform: uppercase; color: var(--pv-muted); }
.pv .pv-stat b { display: block; margin-top: 4px; font-family: ui-monospace, 'JetBrains Mono', Consolas, monospace; font-weight: 500; font-size: 1.1rem; color: var(--pv-ink); }

.pv .pv-empty {
  display: flex; flex-direction: column; align-items: center; justify-content: center; gap: 12px;
  min-height: 240px; padding: 24px; text-align: center; color: var(--pv-muted);
  border: 1.5px dashed var(--pv-line); border-radius: 12px;
}
.pv .pv-empty p { margin: 0; }

/* buttons */
.pv-run, .pv-ghost { display: inline-flex !important; align-items: center; justify-content: center; gap: 10px; }
.pv-run img, .pv-ghost img { width: 18px; height: 18px; margin: 0 !important; }
.dark .pv-ghost img { filter: invert(1); }
.pv-actions { gap: 12px !important; }

@media (max-width: 760px) {
  .pv .pv-grid, .pv .pv-steps { grid-template-columns: 1fr; }
  .pv .pv-step, .pv .pv-step:first-child { padding: 16px 0; border-left: 0; border-top: 1px solid var(--pv-line); }
  .pv .pv-pagehead-main { flex-direction: column; }
}
"""
