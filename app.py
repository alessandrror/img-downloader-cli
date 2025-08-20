import os
import random
import requests
from PIL import Image
from io import BytesIO
from fpdf import FPDF

# List of User-Agents to simulate different browsers
USER_AGENTS = [
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, likeF Gecko) Chrome/115.0 Safari/537.36",
    "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.0 Safari/605.1.15",
    "Mozilla/5.0 (X11; Ubuntu; Linux x86_64; rv:115.0) Gecko/20100101 Firefox/115.0",
    "Mozilla/5.0 (iPhone; CPU iPhone OS 16_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/16.0 Mobile/15E148 Safari/604.1",
    "Mozilla/5.0 (Linux; Android 12; Pixel 6) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/114.0 Mobile Safari/537.36",
]

# === CONFIGURATION ===

# Ask for the file with URLs
urls_file = input("Enter the name of the .txt file with the URLs: ").strip()

# Output folder
output_folder = input("Enter the output folder name: ").strip() or "images"
os.makedirs(output_folder, exist_ok=True)

# Image filename prefix
image_prefix = input("Enter the prefix for image: ").strip() or "img"

# Output format for images
output_format = (
    input("Enter the output image format (e.g., png, jpg): ").strip().lower() or "png"
)

# Output PDF name
pdf_name = (
    input("Enter the output PDF file name (e.g., file.pdf): ").strip() or "merged.pdf"
)

# === DOWNLOAD IMAGES ===

# Read URLs from file
with open(urls_file, "r", encoding="utf-8") as f:
    urls = [line.strip() for line in f if line.strip()]

downloaded_images = []

for i, url in enumerate(urls, start=1):
    success = False

    # up to 3 attempts with different User-Agent
    for attempt in range(3):
        headers = {"User-Agent": random.choice(USER_AGENTS)}
        try:
            print(
                f"Downloading {url} (attempt {attempt+1}) with UA: {headers['User-Agent'][:30]}..."
            )
            response = requests.get(url, headers=headers, timeout=20)
            response.raise_for_status()

            # Load image into memory
            img = Image.open(BytesIO(response.content))

            # Output file path
            output_path = os.path.join(
                output_folder, f"{image_prefix}_{i}.{output_format}"
            )

            # Save image in chosen format
            img.save(output_path, format=output_format.upper())
            downloaded_images.append(output_path)

            print(f"✅ Saved as {output_path}")
            success = True
            break

        except Exception as e:
            print(f"❌ Error on attempt {attempt+1} for {url}: {e}")

    if not success:
        print(f"⚠️ Failed to download {url} after 3 attempts.")

# === CREATE PDF ===

if downloaded_images:
    pdf = FPDF(unit="pt")

    for img_path in downloaded_images:
        try:
            img = Image.open(img_path)
            width, height = img.size

            # Convert px to points (1 px ≈ 0.75 pt at 96 dpi)
            w_pt, h_pt = width * 0.75, height * 0.75

            pdf.add_page(format=(w_pt, h_pt))
            pdf.image(img_path, 0, 0, w_pt, h_pt)

        except Exception as e:
            print(f"⚠️ Could not add {img_path} to PDF: {e}")

    pdf.output(pdf_name)
    print(f"\n📄 PDF successfully created: {pdf_name}")
else:
    print("❌ No images were downloaded, PDF was not created.")
