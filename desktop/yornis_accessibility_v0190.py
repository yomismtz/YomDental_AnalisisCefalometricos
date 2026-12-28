from __future__ import annotations

"""Color-vision accessibility primitives shared by every YOM Dental workspace.

The mode never relies on hue alone: status is exposed through text, symbols,
line styles and distinct shapes. Bird identity palettes remain available.
"""

from dataclasses import dataclass

MODES = ("standard", "protanopia", "deuteranopia", "tritanopia", "high_contrast")
MODE_LABELS_ES = {
    "standard": "Color original",
    "protanopia": "Accesibilidad rojo-verde (protanopia)",
    "deuteranopia": "Accesibilidad rojo-verde (deuteranopia)",
    "tritanopia": "Accesibilidad azul-amarillo (tritanopia)",
    "high_contrast": "Alto contraste",
}

# A color-vision-safe categorical set (blue / orange / purple / charcoal),
# accompanied by text labels and distinct glyphs. Avoid red-vs-green encoding.
STATUS = {
    "complete": {"label": "Completado", "symbol": "✓", "color": "#0072B2", "line": "solid"},
    "in_progress": {"label": "En análisis", "symbol": "●", "color": "#E69F00", "line": "dash"},
    "pending": {"label": "Pendiente", "symbol": "◇", "color": "#6F4C9B", "line": "dot"},
    "incomplete": {"label": "Incompleto", "symbol": "!", "color": "#D55E00", "line": "dashdot"},
    "excluded": {"label": "Excluido", "symbol": "×", "color": "#333333", "line": "longdash"},
}

@dataclass(frozen=True)
class AccessibilityTokens:
    background: str
    surface: str
    text: str
    muted: str
    primary: str
    secondary: str
    accent: str
    border: str
    focus: str


TOKENS = {
    "standard": None,
    "protanopia": AccessibilityTokens("#F7F9FC", "#FFFFFF", "#17212B", "#465565", "#0072B2", "#E69F00", "#6F4C9B", "#697887", "#000000"),
    "deuteranopia": AccessibilityTokens("#F7F9FC", "#FFFFFF", "#17212B", "#465565", "#0072B2", "#E69F00", "#6F4C9B", "#697887", "#000000"),
    "tritanopia": AccessibilityTokens("#F8F8F8", "#FFFFFF", "#1C1C1C", "#4A4A4A", "#B44E00", "#0067A5", "#7A3E9D", "#666666", "#000000"),
    "high_contrast": AccessibilityTokens("#FFFFFF", "#FFFFFF", "#000000", "#292929", "#003B73", "#8A3B00", "#4B267A", "#333333", "#000000"),
}


def normalize_mode(value: str | None) -> str:
    value = str(value or "standard").strip().lower()
    return value if value in MODES else "standard"


def tokens_for(mode: str | None) -> dict | None:
    tokens = TOKENS[normalize_mode(mode)]
    if tokens is None:
        return None
    return {
        "bg": tokens.background, "panel": tokens.surface, "panel_alt": "#E8EEF3",
        "text": tokens.text, "muted": tokens.muted, "primary": tokens.primary,
        "primary_dark": "#003B5C" if normalize_mode(mode) != "high_contrast" else "#001F3D",
        "primary_soft": "#D8EAF5", "secondary": tokens.secondary,
        "secondary_dark": "#754900", "accent": tokens.accent,
        "accent_soft": "#EEE6F5", "tertiary": "#6F4C9B", "warning": "#E69F00",
        "danger": "#D55E00", "canvas": "#111111", "border": tokens.border,
        "focus": tokens.focus,
    }


def status_descriptor(status: str, mode: str | None = None) -> dict:
    key = str(status).strip().lower()
    if key not in STATUS:
        key = "pending"
    item = dict(STATUS[key])
    if normalize_mode(mode) == "high_contrast":
        item["color"] = "#000000"
        item["line"] = "solid" if key == "complete" else item["line"]
    return item


def status_text(status: str, mode: str | None = None) -> str:
    item = status_descriptor(status, mode)
    return f'{item["symbol"]} {item["label"]}'


def colorblind_safe_series() -> tuple[str, ...]:
    """Colors for graphs and plotted series; use markers/linestyles too."""
    return ("#0072B2", "#E69F00", "#6F4C9B", "#D55E00", "#333333")


def line_style_for(index: int) -> str:
    return ("solid", "dash", "dot", "dashdot", "longdash")[int(index) % 5]


def marker_for(index: int) -> str:
    return ("o", "s", "^", "D", "x")[int(index) % 5]
