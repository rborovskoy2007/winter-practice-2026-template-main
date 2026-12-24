"""Три картинки разных пропорций в одной полоске: с обрезкой и с полями."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageOps

W, H, GAP = 200, 150, 10
SIZES = [(400, 300), (300, 500), (600, 250)]


def picture(size):
    image = Image.new("RGB", size, "#4a7a96")
    draw = ImageDraw.Draw(image)
    draw.rectangle((0, 0, size[0] - 1, size[1] - 1), outline="red", width=20)
    draw.ellipse((size[0] // 2 - 60, size[1] // 2 - 60, size[0] // 2 + 60, size[1] // 2 + 60), fill="gold")
    return image


def strip(method):
    sheet = Image.new("RGB", (W + 2 * GAP, 3 * H + 4 * GAP), "white")
    for i, size in enumerate(SIZES):
        sheet.paste(method(picture(size), (W, H)), (GAP, GAP + i * (H + GAP)))
    return sheet


if __name__ == "__main__":
    Path("output").mkdir(exist_ok=True)
    for name, method in (("three_fit", ImageOps.fit),
                         ("three_pad", lambda im, s: ImageOps.pad(im, s, color="#dddddd"))):
        result = strip(method)
        result.save(f"output/{name}.png")
        print(name, result.size)
