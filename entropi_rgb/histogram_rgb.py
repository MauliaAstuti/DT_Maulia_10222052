from PIL import Image
import matplotlib.pyplot as plt
import numpy as np

def plot_histogram(image_path):
    img = Image.open(image_path).convert("RGB")
    r, g, b = img.split()

    plt.figure(figsize=(12, 4))

  
    plt.subplot(1, 3, 1)
    plt.hist(np.array(r).flatten(), bins=256)
    plt.title("Histogram - Red")

    plt.subplot(1, 3, 2)
    plt.hist(np.array(g).flatten(), bins=256)
    plt.title("Histogram - Green")

    plt.subplot(1, 3, 3)
    plt.hist(np.array(b).flatten(), bins=256)
    plt.title("Histogram - Blue")

    plt.tight_layout()
    plt.show()

plot_histogram("foto_rgb.jpg")
