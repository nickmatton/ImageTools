#!/usr/bin/env python3
"""Remove the background from a black & white JPG or PNG image via thresholding."""

import argparse
import sys
from pathlib import Path

from PIL import Image


def main():
    parser = argparse.ArgumentParser(description="Remove background from a B&W image.")
    parser.add_argument("input", help="Path to input image (JPG or PNG)")
    parser.add_argument(
        "-o", "--output",
        help="Path to output image (default: <input>_nobg.png)",
    )
    parser.add_argument(
        "-t", "--threshold",
        type=int, default=230,
        help="Brightness cutoff (0-255). Pixels above this become transparent. Default: 230",
    )
    args = parser.parse_args()

    input_path = Path(args.input)
    if not input_path.exists():
        sys.exit(f"Error: file not found: {input_path}")

    suffix = input_path.suffix.lower()
    if suffix not in (".jpg", ".jpeg", ".png"):
        sys.exit(f"Error: unsupported format '{suffix}'. Use JPG or PNG.")

    output_path = Path(args.output) if args.output else input_path.with_name(f"{input_path.stem}_nobg.png")

    img = Image.open(input_path).convert("RGBA")
    grayscale = img.convert("L")

    # Build alpha mask: light pixels (background) become transparent
    alpha = grayscale.point(lambda p: 0 if p > args.threshold else 255)
    img.putalpha(alpha)

    img.save(output_path, format="PNG")
    print(f"Saved transparent PNG to {output_path}")


if __name__ == "__main__":
    main()
