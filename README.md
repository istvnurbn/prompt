<h3 align="center">
	<img src="https://raw.githubusercontent.com/catppuccin/catppuccin/main/assets/logos/exports/1544x1544_circle.png" width="100" alt="Logo"/><br/>
	<img src="https://raw.githubusercontent.com/catppuccin/catppuccin/main/assets/misc/transparent.png" height="30" width="0px"/>
	Catppuccin for <a href="https://panic.com/prompt/">Prompt 3</a>
	<img src="https://raw.githubusercontent.com/catppuccin/catppuccin/main/assets/misc/transparent.png" height="30" width="0px"/>
</h3>

<p align="center">
	<a href="https://github.com/catppuccin/prompt/stargazers"><img src="https://img.shields.io/github/stars/catppuccin/prompt?colorA=363a4f&colorB=b7bdf8&style=for-the-badge"></a>
	<a href="https://github.com/catppuccin/prompt/issues"><img src="https://img.shields.io/github/issues/catppuccin/prompt?colorA=363a4f&colorB=f5a97f&style=for-the-badge"></a>
	<a href="https://github.com/catppuccin/prompt/contributors"><img src="https://img.shields.io/github/contributors/catppuccin/prompt?colorA=363a4f&colorB=a6da95&style=for-the-badge"></a>
</p>

<p align="center">
	<img src="assets/preview.webp"/>
</p>

## Previews

<details>
<summary>🌻 Latte</summary>
<img src="assets/latte.webp" width="400"/>
</details>
<details>
<summary>🪴 Frappé</summary>
<img src="assets/frappe.webp" width="400"/>
</details>
<details>
<summary>🌺 Macchiato</summary>
<img src="assets/macchiato.webp" width="400"/>
</details>
<details>
<summary>🌿 Mocha</summary>
<img src="assets/mocha.webp" width="400"/>
</details>

## Usage

1. Download the theme of your choice from [`themes/`](themes/).

   | Flavor       | Always this flavor                                                         | Latte in light mode, this flavor in dark mode                                          |
   | ------------ | -------------------------------------------------------------------------- | -------------------------------------------------------------------------------------- |
   | 🌻 Latte     | [catppuccin-latte](themes/catppuccin-latte.promptTheme)         |                                                                                        |
   | 🪴 Frappé    | [catppuccin-frappe](themes/catppuccin-frappe.promptTheme)       | [catppuccin-latte-frappe](themes/catppuccin-latte-frappe.promptTheme)       |
   | 🌺 Macchiato | [catppuccin-macchiato](themes/catppuccin-macchiato.promptTheme) | [catppuccin-latte-macchiato](themes/catppuccin-latte-macchiato.promptTheme) |
   | 🌿 Mocha     | [catppuccin-mocha](themes/catppuccin-mocha.promptTheme)         | [catppuccin-latte-mocha](themes/catppuccin-latte-mocha.promptTheme)         |

2. Import it:
   - **iPhone and iPad**: Tap the gear icon in the top right corner, then **Themes** > **Import Theme...** and choose the file.
   - **macOS**: Open **Settings** > **Themes**, click the **...** button, then **Import...** and choose the file.
3. Select the imported theme. On iPhone and iPad, it is listed below the default themes.

## Development

The files in `themes/` are generated. Edit [`prompt.tera`](prompt.tera), run it with [Whiskers](https://whiskers.catppuccin.com/), then check the result with Python 3.8 or newer:

```bash
whiskers prompt.tera
python3 test.py
```

## 💝 Thanks to

- [istvnurbn](https://github.com/istvnurbn)

&nbsp;

<p align="center">
	<img src="https://raw.githubusercontent.com/catppuccin/catppuccin/main/assets/footers/gray0_ctp_on_line.svg?sanitize=true" />
</p>

<p align="center">
	Copyright &copy; 2021-present <a href="https://github.com/catppuccin" target="_blank">Catppuccin Org</a>
</p>

<p align="center">
	<a href="https://github.com/catppuccin/catppuccin/blob/main/LICENSE"><img src="https://img.shields.io/static/v1.svg?style=for-the-badge&label=License&message=MIT&logoColor=d9e0ee&colorA=363a4f&colorB=b7bdf8"/></a>
</p>
