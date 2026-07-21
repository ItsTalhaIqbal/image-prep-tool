# Image Prep Tool

A Python tool for bulk background removal of product images using AI. It automatically removes image backgrounds, crops the product, adds configurable padding, applies a light gray background, and exports optimized images in WebP, PNG, or JPEG format.

## Features

- Background removal using `rembg`
- Batch process multiple images at once
- Automatic product cropping
- Configurable padding around products
- Customizable light gray background
- Export in WebP, PNG, or JPEG
- Progress bar for bulk processing
- High-quality optimized output

## Requirements

- Python 3.9+
- Pillow
- rembg
- tqdm

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/image-prep-tool.git
cd bulk-bg-web
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Or install manually:

```bash
pip install pillow rembg tqdm
```

## Usage

```bash
python main.py --input input_images
```

### Custom Output Folder

```bash
python main.py --input input_images --output output_images
```

### Export as PNG

```bash
python main.py --input input_images --format png
```

### Export as JPEG

```bash
python main.py --input input_images --format jpg
```

### Change Background Color

```bash
python main.py --input input_images --gray 240
```

### Add Product Padding

```bash
python main.py --input input_images --padding 15
```

## Supported Input Formats

- PNG
- JPG
- JPEG
- WEBP
- BMP
- TIFF

## Output Formats

- WebP (Recommended)
- PNG
- JPEG


## Notes

- Best results are achieved with clean product images.
- Images containing complex or inconsistent backgrounds may produce less accurate results due to AI segmentation limitations.

## License

MIT License
