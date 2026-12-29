"""Read-only PNG geometry test. Requires Pillow."""
import sys
from PIL import Image

def verify(path):
    with Image.open(path) as im:
        if im.size != (1024,1024) or im.format != "PNG":
            raise ValueError("Expected a 1024 x 1024 PNG")
        alpha = im.convert("RGBA").getchannel("A")
    box = alpha.point(lambda a: 255 if a>=128 else 0).getbbox()
    if box != (42,42,982,982):
        raise ValueError(f"Off-center or wrong diameter: {box}")
    for y in range(1024):
        for x in range(1024):
            d2 = (x-511.5)**2 + (y-511.5)**2
            if (d2 < 469**2 and alpha.getpixel((x,y))<254) or (d2 > 471**2 and alpha.getpixel((x,y))>1):
                raise ValueError(f"Unexpected transparency or protrusion at {x},{y}")
    print(path, "OK: circular silhouette, diameter 940, margins 42")

if __name__ == "__main__":
    if len(sys.argv)<2:
        sys.exit("Usage: python3 scripts/check_circle.py avatar.png")
    for path in sys.argv[1:]:
        verify(path)
