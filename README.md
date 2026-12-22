# Fetcher

A simple `neofetch` alternative, written in Python.

## Features

1. **Customizability:** Easily add or remove elements to your liking.
2. **Portability:** Lightweight and comes in at less than 20 Megabytes.
3. **Custom ASCII Art:** Full support for custom ASCII art layouts.
4. One-line layout: For smaller screens (WIP, May not look the best)

## Roadmap
- Matugen colors support: for matching the colors with your wallpaper, fellow matugen users
- Configuration file: for easier customizability

### Regular layout preview
![Preview](./preview.png)

#### With ASCII Art
![ASCII Preview](./ascii-preview.png)

### Nitch layout preview

![Nitch Preview](./nitch.png)

## Oneline preview
![Oneline Preview](./oneliner.png)
## How to Use

### 0. Install deps

Install Python and pipx (Arch; other distros may vary):
```bash
sudo pacman -S python pipx
```

### 1. Clone the repository & enter its directory
```bash
git clone https://github.com/hamzadotjs/Fetcher.git
cd Fetcher
```

### 2. Install with pipx
```bash
pipx install -e .
```

### 3. Enjoy!

---

## Usage
### Using modes.
Each mode has its own flag, for example:
```bash
fetcher --nitch
```
uses the nitch layout, and so for each layout, oneline is `fetcher --oneline`
### Custom ascii art
for using custom ascii art, you need to use the `--ascii` flag and then supply the file path.
Example:
```bash
fetcher --ascii ~/ascii/arch.txt
```

---

## Alternative: Standalone Binary 
> [!WARNING]
> This method is not supported, continue at your own risk. And this method might not work at all.


If you prefer a single executable instead:

### 1. Install PyInstaller
```bash
pipx install pyinstaller
```

### 2. Build Fetcher
```bash
pyinstaller --onefile main.py
```

### 3. Add to PATH
```bash
ln -sf /path/to/Fetcher/dist/main ~/.local/bin/fetcher
```

## Credits
- [nitch](https://github.com/ssleert/nitch) : Inspiration for the `--nitch` layout
- [fastfetch](https://github.com/fastfetch-cli/fastfetch) : The initial reason to start this project
