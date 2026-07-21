

import os
import sys
import argparse
from io import BytesIO

from PIL import Image
from rembg import remove
from tqdm import tqdm


VALID_EXTENSIONS = (".png", ".jpg", ".jpeg", ".webp", ".bmp", ".tiff")


def parse_args():
    parser = argparse.ArgumentParser(description="Bulk background remover with light gray background.")
    parser.add_argument("--input", required=True, help="Input folder path jahan images hain")
    parser.add_argument("--output", default="output_images", help="Output folder path")
    parser.add_argument("--gray", type=int, default=235, help="Gray shade value 0-255 (default 235)")
    parser.add_argument("--format", choices=["jpg", "png", "webp"], default="webp",
                         help="Output format: webp (recommended - small size + high quality), png (lossless) ya jpg")
    parser.add_argument("--padding", type=int, default=10,
                         help="Product ke around khaali margin, percentage mai (default 10)")
    return parser.parse_args()


def process_image(input_path, output_path, gray_value, out_format, padding_percent=10):
    with open(input_path, "rb") as f:
        input_bytes = f.read()

    output_bytes = remove(input_bytes)

    fg_image = Image.open(BytesIO(output_bytes)).convert("RGBA")

    alpha = fg_image.split()[-1]
    bbox = alpha.getbbox()  \

    if bbox:
        fg_cropped = fg_image.crop(bbox)
    else:
        fg_cropped = fg_image  

    product_w, product_h = fg_cropped.size

    pad_x = int(product_w * (padding_percent / 100))
    pad_y = int(product_h * (padding_percent / 100))

    canvas_w = product_w + (2 * pad_x)
    canvas_h = product_h + (2 * pad_y)

    final_w = max(canvas_w, fg_image.width)
    final_h = max(canvas_h, fg_image.height)

    bg_color = (gray_value, gray_value, gray_value, 255)
    background = Image.new("RGBA", (final_w, final_h), bg_color)

    paste_x = (final_w - product_w) // 2
    paste_y = (final_h - product_h) // 2
    background.paste(fg_cropped, (paste_x, paste_y), fg_cropped)

    if out_format == "png":
        final_image = background.convert("RGB")
        final_image.save(output_path, format="PNG", optimize=True)
    elif out_format == "webp":
        final_image = background.convert("RGB")
        final_image.save(output_path, format="WEBP", quality=95, method=6)
    else:
        final_image = background.convert("RGB")
        final_image.save(output_path, format="JPEG", quality=100, subsampling=0)


def main():
    args = parse_args()

    input_folder = args.input
    output_folder = args.output
    gray_value = max(0, min(255, args.gray))
    out_format = args.format
    padding_percent = args.padding

    if not os.path.isdir(input_folder):
        print(f"Error: Input folder '{input_folder}' exist nahi karta. Sahi path do.")
        sys.exit(1)

    os.makedirs(output_folder, exist_ok=True)

    files = [f for f in os.listdir(input_folder) if f.lower().endswith(VALID_EXTENSIONS)]

    if not files:
        print(f"'{input_folder}' mai koi supported image nahi mili.")
        sys.exit(0)

    print(f"Total {len(files)} images mili. Processing shuru ho rahi hai...\n")

    success_count = 0
    error_files = []

    for filename in tqdm(files, desc="Processing", unit="img"):
        input_path = os.path.join(input_folder, filename)
        name_without_ext = os.path.splitext(filename)[0]
        ext_map = {"jpg": "jpg", "png": "png", "webp": "webp"}
        ext = ext_map[out_format]
        output_path = os.path.join(output_folder, f"{name_without_ext}.{ext}")

        try:
            process_image(input_path, output_path, gray_value, out_format, padding_percent)
            success_count += 1
        except Exception as e:
            error_files.append((filename, str(e)))

    print(f"\nDone! {success_count}/{len(files)} images successfully process hui.")
    print(f"Output folder: {os.path.abspath(output_folder)}")

    if error_files:
        print(f"\n{len(error_files)} images mai error aaya:")
        for fname, err in error_files:
            print(f"  - {fname}: {err}")


if __name__ == "__main__":
    main()