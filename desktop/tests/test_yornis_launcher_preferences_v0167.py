from __future__ import annotations

import sys
import unittest
from pathlib import Path

DESKTOP = Path(__file__).resolve().parents[1]
if str(DESKTOP) not in sys.path:
    sys.path.insert(0, str(DESKTOP))

import yornis_launcher_preferences_v0167 as preferences


class LauncherPreferencesV0167Tests(unittest.TestCase):
    def test_font_options_are_available(self):
        self.assertIn("Segoe UI", preferences.FONT_FAMILIES)
        self.assertIn("Arial", preferences.FONT_FAMILIES)
        self.assertIn(10, preferences.FONT_SIZES)
        self.assertIn(24, preferences.FONT_SIZES)

    def test_main_launcher_does_not_insert_intermediate_workspace_screen(self):
        source = Path(preferences.__file__).read_text(encoding="utf-8")
        decorate = source.split("def _decorate(launcher) -> None:", 1)[1].split("\ndef install(", 1)[0]
        self.assertIn("main launcher already exposes", decorate)
        self.assertNotIn('text="INICIAL"', decorate)
        self.assertNotIn('text="INICIAR  →"', decorate)
        self.assertNotIn("mode_box.pack_forget()", decorate)
        self.assertNotIn("_expand_workspace_chooser(launcher, mode_box)", decorate)
        self.assertNotIn('text="Elige tu espacio de trabajo"', decorate)
        self.assertIn("_apply_typography(", decorate)
        self.assertIn("_install_horizontal_scroll(launcher)", decorate)

    def test_bullet_copy_is_centered_and_wrap_width_scales_with_font(self):
        source = Path(preferences.__file__).read_text(encoding="utf-8")
        self.assertIn('anchor="center", justify="center"', source)
        self.assertIn("base * scale", source)

    def test_horizontal_and_vertical_launcher_scrolling(self):
        source = Path(preferences.__file__).read_text(encoding="utf-8")
        self.assertIn('orient="horizontal"', source)
        self.assertIn('orient="vertical"', source)
        self.assertIn("<Shift-MouseWheel>", source)

    def test_startup_uses_bird_chorus_and_start_uses_selected_palette(self):
        source = Path(preferences.__file__).read_text(encoding="utf-8")
        self.assertIn("chorus_{volume}.wav", source)
        self.assertIn("bird_audio.play_bird_signature(yornis_theme.current_theme_name(), launcher)", source)


if __name__ == "__main__":
    unittest.main()
