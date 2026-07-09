# py-screenshot-crop 📸

Screenshot and crop tool for macOS/Linux with OCR support.

## Quick Start

### Dependencies

> ⚠️ Use `python3 -m pip install` to ensure correct Python environment.

```bash
# Python packages
python3 -m pip install pytesseract Pillow

# System: Tesseract OCR
brew install tesseract   # macOS
sudo apt install tesseract-ocr  # Linux
```

### Usage

```bash
# Interactive screenshot (select area)
python3 screenshot.py -s

# Full screen
python3 screenshot.py -s -f

# Crop image
python3 screenshot.py -c photo.png --left 0 --top 0 --width 800 --height 600
```

## Options

| Flag | Description |
|------|-------------|
| `-s` | Screenshot mode |
| `-f` | Full screen (with `-s`) |
| `-c` | Crop mode |
| `--ocr` | Extract text with OCR |

## License

MIT
