from __future__ import annotations

import sys
import unittest
from pathlib import Path

DESKTOP = Path(__file__).resolve().parents[1]
if str(DESKTOP) not in sys.path:
    sys.path.insert(0, str(DESKTOP))

import yornis_theme
import yornis_aesthetic_v0180 as aesthetic


class PremiumAestheticV0180Tests(unittest.TestCase):
    def test_all_25_palettes_have_ten_colors_and_valid_theme_tokens(self):
        self.assertEqual(len(yornis_theme.BIRD_COLOR_SWATCHES), 25)
        self.assertEqual(len(yornis_theme.THEMES), 25)
        for name, colors in yornis_theme.BIRD_COLOR_SWATCHES.items():
            with self.subTest(bird=name):
                self.assertEqual(len(colors), 10)
                theme = yornis_theme.THEMES[name]
                for key in ("bg", "panel", "panel_alt", "text", "muted",
                            "primary", "primary_dark", "secondary", "accent", "border"):
                    self.assertRegex(theme[key], r"^#[0-9A-Fa-f]{6}$")

    def test_palette_action_text_remains_accessible(self):
        for name, theme in yornis_theme.THEMES.items():
            with self.subTest(bird=name):
                for token in ("primary", "secondary", "primary_dark", "secondary_dark"):
                    background = theme[token]
                    foreground = yornis_theme.readable_foreground(background)
                    self.assertGreaterEqual(
                        yornis_theme.contrast_ratio(foreground, background), 4.5
                    )

    def test_aesthetic_layer_is_idempotent(self):
        self.assertTrue(aesthetic.install())
        self.assertTrue(aesthetic.install())
        self.assertEqual(aesthetic.VERSION, "0.18.0")


if __name__ == "__main__":
    unittest.main()
