#!/usr/bin/env python3
"""Generate the Catppuccin themes for Prompt 3. Needs only Python 3.8+.

A .promptTheme is an NSKeyedArchiver plist, and every color in it also carries
a base64 copy of its RGB values, so it is built here instead of with a template.
"""

import plistlib
import struct
import uuid
from pathlib import Path

OUT = Path(__file__).resolve().parent / "themes"

# https://github.com/catppuccin/palette (v1.8.0)
ANSI = ["Black", "Red", "Green", "Yellow", "Blue", "Magenta", "Cyan", "White"]
FLAVORS = {
    "latte": {
        "name": "Latte",
        "text": "4c4f69", "base": "eff1f5", "rosewater": "dc8a78", "overlay2": "7c7f93",
        "normal": "5c5f77 d20f39 40a02b df8e1d 1e66f5 ea76cb 179299 acb0be",
        "bright": "6c6f85 de293e 49af3d eea02d 456eff fe85d8 2d9fa8 bcc0cc",
    },
    "frappe": {
        "name": "Frappé",
        "text": "c6d0f5", "base": "303446", "rosewater": "f2d5cf", "overlay2": "949cbb",
        "normal": "51576d e78284 a6d189 e5c890 8caaee f4b8e4 81c8be a5adce",
        "bright": "626880 e67172 8ec772 d9ba73 7b9ef0 f2a4db 5abfb5 b5bfe2",
    },
    "macchiato": {
        "name": "Macchiato",
        "text": "cad3f5", "base": "24273a", "rosewater": "f4dbd6", "overlay2": "939ab7",
        "normal": "494d64 ed8796 a6da95 eed49f 8aadf4 f5bde6 8bd5ca a5adcb",
        "bright": "5b6078 ec7486 8ccf7f e1c682 78a1f6 f2a9dd 63cbc0 b8c0e0",
    },
    "mocha": {
        "name": "Mocha",
        "text": "cdd6f4", "base": "1e1e2e", "rosewater": "f5e0dc", "overlay2": "9399b2",
        "normal": "45475a f38ba8 a6e3a1 f9e2af 89b4fa f5c2e7 94e2d5 a6adc8",
        "bright": "585b70 f37799 89d88b ebd391 74a8fc f2aede 6bd7ca bac2de",
    },
}


def blend(fg, bg, alpha):
    """Flatten fg at the given opacity onto bg."""
    pairs = zip(bytes.fromhex(fg), bytes.fromhex(bg))
    return bytes(round(f * alpha + b * (1 - alpha)) for f, b in pairs).hex()


def theme_colors(flavor):
    """Map Prompt's color fields to hex values, following the style guide."""
    colors = {
        "backgroundColor": flavor["base"],
        "textColor": flavor["text"],
        "boldTextColor": flavor["text"],
        "cursorColor": flavor["rosewater"],
        # The style guide asks for Overlay 2 at 20-30% opacity. Prompt exports
        # opaque selection colors, so the blend is done here.
        "selectionColor": blend(flavor["overlay2"], flavor["base"], 0.25),
    }
    for name, normal, bright in zip(ANSI, flavor["normal"].split(), flavor["bright"].split()):
        colors[f"ANSI{name}Color"] = normal
        colors[f"ANSIBright{name}Color"] = bright
    return colors


def ui_color(hex_value, class_uid):
    """Archive a color the way UIKit does."""
    rgb = [c / 255 for c in bytes.fromhex(hex_value)]
    archived = {
        "$class": class_uid,
        "NSColorSpace": 2,
        "NSRGB": " ".join(f"{c:.3f}".rstrip("0").rstrip(".") for c in rgb).encode(),
        "UIAlpha": 1.0,
        "UIColorComponentCount": 4,
    }
    for name, c in zip(("UIRed", "UIGreen", "UIBlue"), rgb):
        archived[name] = struct.unpack("f", struct.pack("f", c))[0]
        archived[f"{name}-Double"] = c
    return archived


def build(name, light, dark):
    """Archive a theme. With light and dark the same, it ignores the system appearance."""
    objects = ["$null", None]

    def add(obj):
        objects.append(obj)
        return {"CF$UID": len(objects) - 1}

    color_class = add({
        "$classes": ["UIColor", "NSObject"],
        "$classhints": ["NSColor"],
        "$classname": "UIColor",
    })
    theme_class = add({
        "$classes": ["PMTTheme", "PMTThemeNotSynced", "SNKObject", "NSObject"],
        "$classname": "PMTTheme",
    })

    theme = {
        "$class": theme_class,
        "name": add(name),
        # Fixed per theme, so regenerating does not change a theme's identity.
        "identifier": add(str(uuid.uuid5(uuid.NAMESPACE_URL, f"catppuccin/prompt/{name}")).upper()),
        "locked": False,
        "opacity": 1.0,
        "opacityDark": 1.0,
        "showTextGlow": False,
        "useBoldFonts": True,
        "useBoldFontsDark": True,
        "usesSeparateDarkTheme": light is not dark,
    }
    uids = {}
    for suffix, flavor in (("", light), ("Dark", dark)):
        for key, value in theme_colors(flavor).items():
            if value not in uids:
                uids[value] = add(ui_color(value, color_class))
            theme[key + suffix] = uids[value]
    objects[1] = theme

    return {
        "$archiver": "NSKeyedArchiver",
        "$objects": objects,
        "$top": {"root": {"CF$UID": 1}},
        "$version": 100000,
    }


def main():
    OUT.mkdir(exist_ok=True)
    latte = FLAVORS["latte"]
    themes = {}
    for key, flavor in FLAVORS.items():
        themes[key] = build(f"Catppuccin {flavor['name']}", flavor, flavor)
        if flavor is not latte:
            themes[f"latte-{key}"] = build(f"Catppuccin Latte + {flavor['name']}", latte, flavor)
    for key, theme in themes.items():
        path = OUT / f"catppuccin-{key}.promptTheme"
        path.write_bytes(plistlib.dumps(theme))
        print(path.relative_to(OUT.parent))


if __name__ == "__main__":
    main()
