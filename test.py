#!/usr/bin/env python3
"""Check the generated themes. Needs only Python 3.8+."""

import plistlib
from pathlib import Path

THEMES = Path(__file__).resolve().parent / "themes"
RGB = ("UIRed-Double", "UIGreen-Double", "UIBlue-Double")

# Expected colors of latte-mocha in light and dark mode
FIELDS = {
    "backgroundColor": ("eff1f5", "1e1e2e"),
    "textColor": ("4c4f69", "cdd6f4"),
    "boldTextColor": ("4c4f69", "cdd6f4"),
    "cursorColor": ("dc8a78", "f5e0dc"),
    "selectionColor": ("d2d5dd", "3b3c4f"),
    "ANSIBlackColor": ("5c5f77", "45475a"),
    "ANSIRedColor": ("d20f39", "f38ba8"),
    "ANSIGreenColor": ("40a02b", "a6e3a1"),
    "ANSIYellowColor": ("df8e1d", "f9e2af"),
    "ANSIBlueColor": ("1e66f5", "89b4fa"),
    "ANSIMagentaColor": ("ea76cb", "f5c2e7"),
    "ANSICyanColor": ("179299", "94e2d5"),
    "ANSIWhiteColor": ("acb0be", "a6adc8"),
    "ANSIBrightBlackColor": ("6c6f85", "585b70"),
    "ANSIBrightRedColor": ("de293e", "f37799"),
    "ANSIBrightGreenColor": ("49af3d", "89d88b"),
    "ANSIBrightYellowColor": ("eea02d", "ebd391"),
    "ANSIBrightBlueColor": ("456eff", "74a8fc"),
    "ANSIBrightMagentaColor": ("fe85d8", "f2aede"),
    "ANSIBrightCyanColor": ("2d9fa8", "6bd7ca"),
    "ANSIBrightWhiteColor": ("bcc0cc", "bac2de"),
}

identifiers = set()

for name in ("latte", "frappe", "macchiato", "mocha", "latte-frappe", "latte-macchiato", "latte-mocha"):
    objects = plistlib.loads((THEMES / f"catppuccin-{name}.promptTheme").read_bytes())["$objects"]
    theme = objects[1]
    separate = "-" in name
    assert theme["usesSeparateDarkTheme"] == separate, name
    identifiers.add(objects[theme["identifier"]["CF$UID"]])

    # The base64 copy of each color holds the same values as its other fields.
    colors = [obj for obj in objects if "NSRGB" in obj]
    assert len(colors) == (40 if separate else 20), f"{name}: {len(colors)} colors"
    for color in colors:
        expected = " ".join(f"{color[channel]:.3f}" for channel in RGB)
        assert color["NSRGB"].decode() == expected, f"{name}: NSRGB is {color['NSRGB']}, expected {expected}"
        assert all(color[channel.replace("-Double", "")] == color[channel] for channel in RGB), f"{name}: {color}"
        assert color["UIAlpha"] == 1, f"{name}: {color} is not opaque"

    # Each field points at the right color.
    for field, expected in FIELDS.items():
        light, dark = theme[field]["CF$UID"], theme[field + "Dark"]["CF$UID"]
        if not separate:
            assert light == dark, f"{name}: {field} differs in dark mode"
        elif name == "latte-mocha":
            actual = tuple(bytes(round(objects[uid][c] * 255) for c in RGB).hex() for uid in (light, dark))
            assert actual == expected, f"{name}: {field} is {actual}, expected {expected}"

assert len(identifiers) == 7, "two themes share an identifier"
print("All themes OK")
