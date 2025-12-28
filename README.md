# BluetoothDefense Wallpaper Browser

A cross-platform wallpaper browser optimized for dual/multi-monitor spanning setups. Built with BluetoothDefense brand aesthetics - dark mode with electric blue accents.

## Features

- **Curated Collection** - Hand-picked dark tech/security themed wallpapers
- **Live Search** - Search Unsplash for new wallpapers
- **Multi-Monitor Preview** - Visual overlay showing how wallpapers span across monitors
- **Favorites** - Save wallpapers locally in browser storage
- **Cross-Platform** - Instructions for Windows, macOS, and Linux
- **Resolution Presets** - Dual 1080p, 1440p, 4K and triple monitor configs
- **One-Click Download** - High-resolution downloads optimized for spanning

## Quick Start

### Option 1: Local File
```bash
# Clone the repo
git clone https://github.com/pdubbbbbs/wallpaper-browser.git

# Open in browser
open index.html  # macOS
start index.html # Windows
xdg-open index.html # Linux
```

### Option 2: Live Site
Visit [wallpapers.bluetoothdefense.com](https://wallpapers.bluetoothdefense.com)

## Setting Spanning Wallpapers

### Windows 10/11
```powershell
# Using included script
powershell -ExecutionPolicy Bypass -File ".\set-wallpaper.ps1" -ImagePath "C:\path\to\image.jpg" -Style Span

# Or manually:
# Settings > Personalization > Background > Choose a fit > Span
```

### macOS
```bash
osascript -e 'tell application "System Events" to tell every desktop to set picture to "/path/to/image.jpg"'
```

### Linux (GNOME)
```bash
gsettings set org.gnome.desktop.background picture-uri "file:///path/to/image.jpg"
gsettings set org.gnome.desktop.background picture-options "spanned"
```

### Linux (KDE Plasma)
```bash
qdbus org.kde.plasmashell /PlasmaShell org.kde.PlasmaShell.evaluateScript '
var allDesktops = desktops();
for (var i = 0; i < allDesktops.length; i++) {
    allDesktops[i].wallpaperPlugin = "org.kde.image";
    allDesktops[i].currentConfigGroup = ["Wallpaper", "org.kde.image", "General"];
    allDesktops[i].writeConfig("Image", "file:///path/to/image.jpg");
}'
```

## Resolution Guide

| Setup | Resolution | Aspect Ratio |
|-------|-----------|--------------|
| Dual 1080p | 3840x1080 | 32:9 |
| Dual 1440p | 5120x1440 | 32:9 |
| Dual 4K | 7680x2160 | 32:9 |
| Triple 1080p | 5760x1080 | 48:9 |
| Triple 1440p | 7680x1440 | 48:9 |

## Tech Stack

- Pure HTML/CSS/JavaScript (no build step)
- Unsplash Source API for dynamic wallpapers
- LocalStorage for favorites persistence
- CSS Grid for responsive gallery layout

## Brand Colors

| Color | Hex | Usage |
|-------|-----|-------|
| Primary | #0081F2 | Accents, buttons |
| Secondary | #1A93FE | Hover states |
| Background | #161618 | Main background |
| Foreground | #DADADA | Text |

## License

MIT License - see [LICENSE](LICENSE)

## Author

**Philip S. Wright** ([@pdubbbbbs](https://github.com/pdubbbbbs))
[BluetoothDefense.com](https://bluetoothdefense.com)
