"""Reusable HTML card builders for DeepShield pages and verdicts."""

from .icons import icon


def meter(label, pct, kind):
    """Render a single horizontal probability meter bar."""
    return (
        f'<div class="pv-meter">'
        f'<div class="pv-meter-head"><span>{label}</span><b>{pct:.1f}%</b></div>'
        f'<div class="pv-meter-track">'
        f'<div class="pv-meter-fill pv-fill-{kind}" style="width:{pct:.1f}%"></div>'
        f'</div></div>'
    )


def verdict_card(kind, headline, note, meters, stats):
    """Render a verdict summary card with probability bars and stat tiles."""
    mark = icon("alert" if kind == "clone" else "shield-check", 26)
    bars = "".join(meter(*m) for m in meters)
    tiles = "".join(
        f'<div class="pv-stat"><span>{k}</span><b>{v}</b></div>' for k, v in stats
    )
    return f"""
    <div class="pv">
      <div class="pv-verdict pv-{kind}">
        <div class="pv-verdict-head">
          <div class="pv-verdict-mark">{mark}</div>
          <div>
            <div class="pv-kicker">Verdict</div>
            <h3>{headline}</h3>
            <p>{note}</p>
          </div>
        </div>
        <div class="pv-meters">{bars}</div>
        <div class="pv-stats">{tiles}</div>
      </div>
    </div>"""


def empty_card(text, icon_name="scan"):
    """Render a dashed placeholder card before any analysis is run."""
    return (
        f'<div class="pv"><div class="pv-empty">'
        f'{icon(icon_name, 28)}<p>{text}</p></div></div>'
    )


def page_head(icon_name, title, blurb, chips, tone):
    """Render the header block for detector sub-pages."""
    chip_html = "".join(f'<span class="pv-chip">{c}</span>' for c in chips)
    return f"""
    <div class="pv">
      <header class="pv-pagehead">
        <a class="pv-back" href="./">{icon("home", 16)}<span>Home</span></a>
        <div class="pv-pagehead-main">
          <div class="pv-tile pv-tile-{tone}">{icon(icon_name, 26)}</div>
          <div>
            <h1>{title}</h1>
            <p>{blurb}</p>
            <div class="pv-chips">{chip_html}</div>
          </div>
        </div>
      </header>
    </div>"""
