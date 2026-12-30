"""SVG icon assets generated once into ASSET_DIR/icons."""

import os

from config import ASSET_DIR

ICONS = {
    "image": (
        '<rect width="18" height="18" x="3" y="3" rx="2"/>'
        '<circle cx="9" cy="9" r="2"/>'
        '<path d="m21 15-3.086-3.086a2 2 0 0 0-2.828 0L6 21"/>'
    ),
    "mic": (
        '<path d="M12 2a3 3 0 0 0-3 3v7a3 3 0 0 0 6 0V5a3 3 0 0 0-3-3Z"/>'
        '<path d="M19 10v2a7 7 0 0 1-14 0v-2"/>'
        '<line x1="12" x2="12" y1="19" y2="22"/>'
    ),
    "waves": (
        '<path d="M2 10v3"/><path d="M6 6v11"/><path d="M10 3v18"/>'
        '<path d="M14 8v7"/><path d="M18 5v13"/><path d="M22 10v3"/>'
    ),
    "scan": (
        '<path d="M3 7V5a2 2 0 0 1 2-2h2"/>'
        '<path d="M17 3h2a2 2 0 0 1 2 2v2"/>'
        '<path d="M21 17v2a2 2 0 0 1-2 2h-2"/>'
        '<path d="M7 21H5a2 2 0 0 1-2-2v-2"/>'
        '<path d="M7 12h10"/>'
    ),
    "arrow": '<path d="M5 12h14"/><path d="m12 5 7 7-7 7"/>',
    "shield-check": (
        '<path d="M20 13c0 5-3.5 7.5-7.66 8.95a1 1 0 0 1-.67-.01C7.5 20.5 4 18 4 13V6'
        'a1 1 0 0 1 1-1c2 0 4.5-1.2 6.24-2.72a1.17 1.17 0 0 1 1.52 0C14.51 3.81 17 5 '
        '19 5a1 1 0 0 1 1 1z"/><path d="m9 12 2 2 4-4"/>'
    ),
    "alert": (
        '<path d="m21.73 18-8-14a2 2 0 0 0-3.48 0l-8 14A2 2 0 0 0 4 21h16'
        'a2 2 0 0 0 1.73-3"/><path d="M12 9v4"/><path d="M12 17h.01"/>'
    ),
    "upload": (
        '<path d="M21 15v4a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2v-4"/>'
        '<polyline points="17 8 12 3 7 8"/>'
        '<line x1="12" x2="12" y1="3" y2="15"/>'
    ),
    "home": (
        '<path d="m3 9 9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/>'
        '<polyline points="9 22 9 12 15 12 15 22"/>'
    ),
    "rotate": (
        '<path d="M3 12a9 9 0 1 0 9-9 9.75 9.75 0 0 0-6.74 2.74L3 8"/>'
        '<path d="M3 3v5h5"/>'
    ),
}

STROKES = {"": "currentColor", "_light": "#ffffff", "_ink": "#0f172a"}


def icons_dir():
    """Return path to the generated icons directory."""
    return os.path.join(ASSET_DIR, "icons")


def write_icons():
    """Generate SVG icon variants on disk and return the total file count."""
    folder = icons_dir()
    os.makedirs(folder, exist_ok=True)
    count = 0
    for name, body in ICONS.items():
        for suffix, stroke in STROKES.items():
            svg = (
                '<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 24 24" '
                f'fill="none" stroke="{stroke}" stroke-width="1.8" '
                f'stroke-linecap="round" stroke-linejoin="round">{body}</svg>'
            )
            with open(os.path.join(folder, f"{name}{suffix}.svg"), "w", encoding="utf-8") as f:
                f.write(svg)
            count += 1
    return count


def icon(name, size=20):
    """Read an inline SVG icon string sized for HTML embedding."""
    path = os.path.join(icons_dir(), f"{name}.svg")
    if not os.path.exists(path):
        write_icons()
    with open(path, encoding="utf-8") as f:
        svg = f.read()
    return svg.replace("<svg ", f'<svg width="{size}" height="{size}" aria-hidden="true" ', 1)


def icon_file(name, tone="light"):
    """Return the path to a button icon SVG file."""
    path = os.path.join(icons_dir(), f"{name}_{tone}.svg")
    if not os.path.exists(path):
        write_icons()
    return path
