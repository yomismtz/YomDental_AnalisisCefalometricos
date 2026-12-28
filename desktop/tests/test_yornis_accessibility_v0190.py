from __future__ import annotations

import sys
import unittest
from pathlib import Path

DESKTOP = Path(__file__).resolve().parents[1]
if str(DESKTOP) not in sys.path:
    sys.path.insert(0, str(DESKTOP))

import yornis_accessibility_v0190 as access


def luminance(hex_color: str) -> float:
    values = [int(hex_color[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    linear = [v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4 for v in values]
    return 0.2126 * linear[0] + 0.7152 * linear[1] + 0.0722 * linear[2]


def contrast(a: str, b: str) -> float:
    first, second = sorted((luminance(a), luminance(b)), reverse=True)
    return (first + 0.05) / (second + 0.05)


class ColorVisionAccessibilityTests(unittest.TestCase):
    def test_all_modes_have_valid_semantic_tokens(self):
        for mode in access.MODES:
            with self.subTest(mode=mode):
                tokens = access.tokens_for(mode)
                if mode == "standard":
                    self.assertIsNone(tokens)
                    continue
                for key in ("bg", "panel", "text", "muted", "primary", "secondary", "accent", "border"):
                    self.assertRegex(tokens[key], r"^#[0-9A-Fa-f]{6}$")
                self.assertGreaterEqual(contrast(tokens["text"], tokens["panel"]), 7.0)
                self.assertGreaterEqual(contrast(tokens["muted"], tokens["panel"]), 4.5)

    def test_statuses_never_depend_on_color_alone(self):
        for status in access.STATUS:
            with self.subTest(status=status):
                item = access.status_descriptor(status, "deuteranopia")
                self.assertTrue(item["label"])
                self.assertTrue(item["symbol"])
                self.assertTrue(item["line"])

    def test_chart_series_have_distinct_markers_and_line_styles(self):
        self.assertEqual(len(set(access.colorblind_safe_series())), 5)
        self.assertEqual(len({access.marker_for(i) for i in range(5)}), 5)
        self.assertEqual(len({access.line_style_for(i) for i in range(5)}), 5)

    def test_unknown_modes_fall_back_safely(self):
        self.assertEqual(access.normalize_mode("unknown"), "standard")
        self.assertEqual(access.status_text("complete", "unknown"), "✓ Completado")


if __name__ == "__main__":
    unittest.main()
