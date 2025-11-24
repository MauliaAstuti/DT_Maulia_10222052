from PIL import Image
import math
from collections import Counter

def channel_entropy(values):
    total = len(values)
    freq = Counter(values)
    return -sum((c/total) * math.log2(c/total) for c in freq.values())

def rgb_entropy(image_path):
    img = Image.open(image_path).convert("RGB")
    pixels = list(img.getdata())

    R = [p[0] for p in pixels]
    G = [p[1] for p in pixels]
    B = [p[2] for p in pixels]

    H_R = channel_entropy(R)
    H_G = channel_entropy(G)
    H_B = channel_entropy(B)
    H_RGB = channel_entropy(pixels)
    return H_R, H_G, H_B, H_RGB

H_R, H_G, H_B, H_RGB = rgb_entropy("foto_rgb.jpg")

print("Entropy Red   :", H_R)
print("Entropy Green :", H_G)
print("Entropy Blue  :", H_B)
print("Entropy RGB (gabungan):", H_RGB)

