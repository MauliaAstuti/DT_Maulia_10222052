import os
import numpy as np
from PIL import Image
from math import log2


folder = r"C:\Users\M S I\OneDrive\Desktop\DT-Maulia\dataset_gambar"

def hitung_entropi(image_path):
    img = Image.open(image_path).convert('L')
    histogram = img.histogram()
    total_pixels = sum(histogram)

    entropi = 0
    for h in histogram:
        if h != 0:
            p = h / total_pixels
            entropi -= p * log2(p)
    return entropi

for file in os.listdir(folder):
    if file.lower().endswith((".jpg", ".png", ".jpeg")):
        path = os.path.join(folder, file)
        nilai = hitung_entropi(path)
        print(f"{file} -> Entropi: {nilai}")
