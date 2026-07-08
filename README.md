# py-screenshot-crop 📸

截图裁剪工具，支持 macOS/Linux。

## 快速开始

```bash
# 交互式截图（选择区域）
python3 screenshot.py -s

# 全屏截图
python3 screenshot.py -s -f

# 裁剪图片
python3 screenshot.py -c photo.png --left 0 --top 0 --width 800 --height 600
```

## 参数

| 参数 | 说明 |
|------|------|
| `-s, --screenshot` | 截图 |
| `-f, --fullscreen` | 全屏截图 |
| `-o, --output` | 输出路径 |
| `-c, --crop` | 裁剪图片 |
| `--left/--top` | 裁剪起始坐标 |
| `--width/--height` | 裁剪尺寸 |
| `--ocr` | OCR 识别文字（需安装 tesseract） |

### Python 依赖

> ⚠️ **注意**：不要用 `pip3 install`，必须用 `python3 -m pip install` 确保装到正确的 Python 环境。

```bash
# 安装 pytesseract 和 Pillow
python3 -m pip install pytesseract Pillow
```

# macOS
brew install tesseract

# Linux
sudo apt install tesseract-ocr
```

## License

MIT