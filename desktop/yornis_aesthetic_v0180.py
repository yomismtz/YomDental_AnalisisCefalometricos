from __future__ import annotations

"""Premium visual refinement for the YOM Dental Windows desktop interface.

Presentation-only layer. It deliberately leaves the cephalometric engine,
measurements, clinical thresholds, persistence and workflows untouched.
"""

import tkinter as tk
from tkinter import ttk

import yornis_theme

VERSION = "0.18.0"
_INSTALLED = False
_ORIGINAL_APPLY = None


def _tokens() -> dict:
    return yornis_theme.THEMES[yornis_theme.current_theme_name()]


def _configure(style, name: str, **kwargs) -> None:
    try:
        style.configure(name, **kwargs)
    except Exception:
        pass


def _map(style, name: str, **kwargs) -> None:
    try:
        style.map(name, **kwargs)
    except Exception:
        pass


def apply_premium_styles(root) -> bool:
    """Apply refined surfaces, typography, states and spacing to an existing Tk root."""
    if _ORIGINAL_APPLY is None:
        return False
    try:
        result = _ORIGINAL_APPLY(root)
    except Exception:
        result = False

    t = _tokens()
    try:
        style = getattr(root, "_yornis_modern_style_v0160", None) or ttk.Style(root)
    except Exception:
        return bool(result)

    ink = t["text"]
    muted = t["muted"]
    primary = t["primary"]
    primary_dark = t["primary_dark"]
    surface = t["panel"]
    raised = t["panel_alt"]
    border = t["border"]
    primary_text = yornis_theme.readable_foreground(primary)
    secondary_text = yornis_theme.readable_foreground(t["secondary"])

    # A quieter, more deliberate design system: warm neutral surfaces,
    # crisp borders, generous rhythm and palette-led accent colors.
    _configure(style, "TFrame", background=t["bg"])
    _configure(style, "Panel.TFrame", background=surface)
    _configure(style, "Surface.TFrame", background=surface)
    _configure(style, "Card.TFrame", background=surface, relief="flat", borderwidth=0)
    _configure(style, "Elevated.TFrame", background=surface, relief="solid",
               borderwidth=1, bordercolor=border)
    _configure(style, "Toolbar.TFrame", background=surface, relief="flat", borderwidth=0)
    _configure(style, "Soft.TFrame", background=raised)

    _configure(style, "TLabel", background=t["bg"], foreground=ink,
               font=("Segoe UI", 10))
    _configure(style, "Panel.TLabel", background=surface, foreground=ink,
               font=("Segoe UI", 10))
    _configure(style, "Hero.TLabel", background=t["bg"], foreground=primary_dark,
               font=("Segoe UI Semibold", 30))
    _configure(style, "Title.TLabel", background=t["bg"], foreground=primary_dark,
               font=("Segoe UI Semibold", 23))
    _configure(style, "Heading.TLabel", background=surface, foreground=primary_dark,
               font=("Segoe UI Semibold", 14))
    _configure(style, "CardTitle.TLabel", background=surface, foreground=primary_dark,
               font=("Segoe UI Semibold", 15))
    _configure(style, "CardBody.TLabel", background=surface, foreground=ink,
               font=("Segoe UI", 10))
    _configure(style, "Caption.TLabel", background=t["bg"], foreground=muted,
               font=("Segoe UI", 9))
    _configure(style, "Muted.TLabel", background=surface, foreground=muted,
               font=("Segoe UI", 9))
    _configure(style, "Metric.TLabel", background=surface, foreground=primary_dark,
               font=("Segoe UI Semibold", 26))
    _configure(style, "Pill.TLabel", background=t["primary_soft"],
               foreground=primary_dark, font=("Segoe UI Semibold", 9), padding=(11, 6))
    _configure(style, "AccentPill.TLabel", background=t["accent_soft"],
               foreground=t["secondary_dark"], font=("Segoe UI Semibold", 9), padding=(11, 6))

    _configure(style, "TButton", font=("Segoe UI Semibold", 10),
               padding=(17, 11), background=raised, foreground=ink,
               borderwidth=0, focusthickness=2, focuscolor=t["accent"])
    _map(style, "TButton",
         background=[("pressed", t["primary_soft"]), ("active", t["primary_soft"]),
                     ("disabled", t["bg"])],
         foreground=[("disabled", muted), ("active", primary_dark)])
    _configure(style, "Primary.TButton", font=("Segoe UI Semibold", 10),
               padding=(20, 13), background=primary, foreground=primary_text,
               borderwidth=0, focusthickness=2, focuscolor=t["accent"])
    _map(style, "Primary.TButton",
         background=[("pressed", primary_dark), ("active", primary_dark),
                     ("disabled", t["primary_soft"])],
         foreground=[("disabled", muted), ("!disabled", yornis_theme.readable_foreground(primary_dark))])
    _configure(style, "Secondary.TButton", font=("Segoe UI Semibold", 10),
               padding=(18, 12), background=t["secondary"], foreground=secondary_text,
               borderwidth=0)
    _map(style, "Secondary.TButton",
         background=[("pressed", t["secondary_dark"]), ("active", t["secondary_dark"])],
         foreground=[("!disabled", yornis_theme.readable_foreground(t["secondary_dark"]))])
    _configure(style, "Ghost.TButton", font=("Segoe UI Semibold", 10),
               padding=(16, 10), background=surface, foreground=primary_dark,
               borderwidth=1, bordercolor=border)
    _map(style, "Ghost.TButton",
         background=[("pressed", t["primary_soft"]), ("active", raised)],
         foreground=[("active", primary_dark)])

    _configure(style, "TEntry", padding=(12, 10), fieldbackground=surface,
               foreground=ink, bordercolor=border, insertcolor=primary_dark,
               lightcolor=primary, darkcolor=border)
    _configure(style, "TCombobox", padding=(11, 9), fieldbackground=surface,
               foreground=ink, background=raised, bordercolor=border,
               arrowcolor=primary_dark)
    _map(style, "TCombobox",
         fieldbackground=[("readonly", surface), ("focus", surface)],
         foreground=[("readonly", ink), ("focus", ink)])
    _configure(style, "TCheckbutton", padding=(8, 7), background=t["bg"],
               foreground=ink, font=("Segoe UI", 10))
    _configure(style, "TRadiobutton", padding=(8, 7), background=t["bg"],
               foreground=ink, font=("Segoe UI", 10))

    _configure(style, "TNotebook", background=t["bg"], borderwidth=0,
               tabmargins=(0, 5, 0, 0), padding=(4, 4))
    _configure(style, "TNotebook.Tab", font=("Segoe UI Semibold", 10),
               padding=(20, 13), background=raised, foreground=muted,
               borderwidth=0)
    _map(style, "TNotebook.Tab",
         background=[("selected", primary), ("active", t["primary_soft"])],
         foreground=[("selected", primary_text), ("active", primary_dark)])
    _configure(style, "TLabelframe", background=surface, borderwidth=1,
               relief="solid", bordercolor=border, padding=(10, 9))
    _configure(style, "TLabelframe.Label", background=surface,
               foreground=primary_dark, font=("Segoe UI Semibold", 10))

    _configure(style, "Treeview", rowheight=42, font=("Segoe UI", 10),
               background=surface, fieldbackground=surface, foreground=ink,
               borderwidth=0)
    _configure(style, "Treeview.Heading", font=("Segoe UI Semibold", 9),
               background=raised, foreground=primary_dark,
               padding=(13, 12), borderwidth=0)
    _map(style, "Treeview",
         background=[("selected", t["primary_soft"])],
         foreground=[("selected", primary_dark)])
    _configure(style, "Vertical.TScrollbar", width=11, background=raised,
               troughcolor=t["bg"], borderwidth=0, arrowcolor=muted)
    _configure(style, "Horizontal.TScrollbar", width=11, background=raised,
               troughcolor=t["bg"], borderwidth=0, arrowcolor=muted)
    _configure(style, "Horizontal.TProgressbar", background=t["secondary"],
               troughcolor=raised, borderwidth=0, thickness=11)

    # Refine classic Tk controls which do not use ttk styles.
    stack = [root]
    while stack:
        parent = stack.pop()
        try:
            children = parent.winfo_children()
        except Exception:
            children = ()
        for widget in children:
            try:
                cls = widget.winfo_class()
                if cls == "Button":
                    widget.configure(relief="flat", bd=0, highlightthickness=0,
                                     bg=raised, fg=ink, activebackground=t["primary_soft"],
                                     activeforeground=primary_dark, padx=16, pady=10,
                                     font=("Segoe UI Semibold", 10), cursor="hand2")
                elif cls == "Menubutton":
                    widget.configure(relief="flat", bd=0, highlightthickness=0,
                                     bg=surface, fg=ink, activebackground=t["primary_soft"],
                                     activeforeground=primary_dark, padx=13, pady=9,
                                     font=("Segoe UI Semibold", 10), cursor="hand2")
                elif cls in {"Radiobutton", "Checkbutton"}:
                    widget.configure(relief="flat", bd=0, bg=t["bg"], fg=ink,
                                     activebackground=t["bg"], activeforeground=primary_dark,
                                     selectcolor=t["primary_soft"], font=("Segoe UI", 10))
                elif cls == "Label":
                    try:
                        widget.configure(fg=ink)
                    except Exception:
                        pass
                elif cls == "Canvas":
                    try:
                        if str(widget.cget("background")).lower() in {"#f0f0f0", "systembuttonface"}:
                            widget.configure(background=t["bg"], highlightthickness=0)
                    except Exception:
                        pass
            except Exception:
                pass
            stack.append(widget)

    try:
        root.configure(background=t["bg"])
        root.option_add("*Font", ("Segoe UI", 10))
        root.option_add("*Menu.font", ("Segoe UI", 10))
    except Exception:
        pass
    return bool(result)


def install() -> bool:
    """Install once; keep the existing theme engine and palette switching intact."""
    global _INSTALLED, _ORIGINAL_APPLY
    if _INSTALLED:
        return True
    try:
        import yornis_modern_ui_v0160 as modern_ui
        _ORIGINAL_APPLY = modern_ui.apply_modern_styles

        def apply(root):
            return apply_premium_styles(root)

        modern_ui.apply_modern_styles = apply
        _INSTALLED = True
        return True
    except Exception:
        return False
