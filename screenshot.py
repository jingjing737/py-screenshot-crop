#!/usr/bin/env python3
"""
py-screenshot-crop — 截图裁剪工具
支持：全屏截图、区域截图、OCR 识别文字
"""
import argparse
import os
import subprocess
import sys
from pathlib import Path

# OCR 依赖
try:
    import pytesseract
    from PIL import Image
    HAS_OCR = True
except ImportError:
    HAS_OCR = False


def take_screenshot(output: str = None, fullscreen: bool = False) -> str:
    """截图，默认保存到 ~/Pictures/Screenshots/"""

    if not output:
        timestamp = __import__("datetime").datetime.now().strftime("%Y%m%d_%H%M%S")
        # 默认保存到 ~/Pictures/Screenshots/
        save_dir = os.path.expanduser("~/Pictures/Screenshots")
        os.makedirs(save_dir, exist_ok=True)
        output = os.path.join(save_dir, f"screenshot_{timestamp}.png")

    # macOS
    if sys.platform == "darwin":
        if fullscreen:
            cmd = ["screencapture", "-x", output]
        else:
            cmd = ["screencapture", "-x", "-i", output]  # -i 交互式选择区域
    # Linux
    elif sys.platform == "linux":
        if fullscreen:
            cmd = ["scrot", output]
        else:
            cmd = ["scrot", "-s", output]
    else:
        return "❌ 不支持的平台"

    try:
        subprocess.run(cmd, check=True)
        return f"✅ 截图已保存: {output}"
    except subprocess.CalledProcessError as e:
        return f"❌ 截图失败: {e}"
    except FileNotFoundError:
        return "❌ 截图工具未安装 (macOS: 内置, Linux: sudo apt install scrot)"


def crop_image(input_path: str, output_path: str = None,
               left: int = None, top: int = None,
               width: int = None, height: int = None) -> str:
    """裁剪图片"""

    if not HAS_OCR:
        return "❌ 需要 Pillow: pip3 install Pillow"

    if not os.path.isfile(input_path):
        return f"❌ 文件不存在: {input_path}"

    img = Image.open(input_path)
    w, h = img.size

    # 默认参数
    left = left or 0
    top = top or 0
    width = width or w
    height = height or h

    # 计算裁剪区域
    right = min(left + width, w)
    bottom = min(top + height, h)

    cropped = img.crop((left, top, right, bottom))

    if not output_path:
        stem = Path(input_path).stem
        output_path = f"{stem}_cropped.png"

    cropped.save(output_path)
    return f"✅ 裁剪完成: {output_path}"


def ocr_image(image_path: str) -> str:
    """OCR 识别文字"""

    if not HAS_OCR:
        return "❌ 需要 pytesseract 和 tesseract:\n  pip3 install pytesseract\n  sudo apt install tesseract-ocr (Linux)\n  brew install tesseract (macOS)"

    if not os.path.isfile(image_path):
        return f"❌ 文件不存在: {image_path}"

    try:
        img = Image.open(image_path)
        text = pytesseract.image_to_string(img, lang='chi_sim+eng')
        return text.strip() or "❌ 未识别到文字"
    except Exception as e:
        return f"❌ OCR 失败: {e}"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="截图裁剪工具")
    parser.add_argument("-s", "--screenshot", action="store_true", help="截图")
    parser.add_argument("-f", "--fullscreen", action="store_true", help="全屏截图")
    parser.add_argument("-o", "--output", help="输出路径")
    parser.add_argument("-c", "--crop", metavar="FILE", help="裁剪图片")
    parser.add_argument("--left", type=int, help="左坐标")
    parser.add_argument("--top", type=int, help="上坐标")
    parser.add_argument("--width", type=int, help="宽度")
    parser.add_argument("--height", type=int, help="高度")
    parser.add_argument("--ocr", metavar="FILE", help="OCR 识别文字")
    args = parser.parse_args()

    if args.screenshot:
        print(take_screenshot(args.output, args.fullscreen))
    elif args.crop:
        print(crop_image(args.crop, args.output,
                        args.left, args.top, args.width, args.height))
    elif args.ocr:
        print(ocr_image(args.ocr))
    else:
        parser.print_help()