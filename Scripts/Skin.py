
from PIL import Image
import json
import os
import sys

def analyze_skin(skin_path, output_path="skin_analysis.json"):

    if not os.path.exists(skin_path):
        raise FileNotFoundError("Minecraft skin not found")

    image = Image.open(skin_path).convert("RGBA")

    width, height = image.size

    if (width, height) not in [(64, 64), (64, 32)]:
        raise ValueError("Expected a 64x64 or 64x32 Minecraft skin")

    pixels = list(image.getdata())

    colors = {}

    for pixel in pixels:
        if pixel[3] > 0:
            color = "#{:02X}{:02X}{:02X}".format(*pixel[:3])
            colors[color] = colors.get(color, 0) + 1

    analysis = {
        "project": "MINECRAFT RE:CODE",
        "skin_file": os.path.basename(skin_path),
        "width": width,
        "height": height,
        "format": "RGBA",
        "transparent_pixels": sum(1 for p in pixels if p[3] == 0),
        "unique_colors": len(colors),
        "dominant_colors": sorted(
            colors.items(),
            key=lambda item: item[1],
            reverse=True
        )[:15],
        "texture_preservation": True
    }

    with open(output_path, "w", encoding="utf-8") as file:
        json.dump(analysis, file, indent=4)

    print(json.dumps(analysis, indent=4))


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python skin.py skin.png")
        sys.exit(1)

    analyze_skin(sys.argv[1])
