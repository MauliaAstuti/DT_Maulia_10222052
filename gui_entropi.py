import tkinter as tk
from tkinter import filedialog
from PIL import Image
import numpy as np
from math import log2

def entropy_channel(channel):
    arr = np.array(channel).flatten()
    hist, _ = np.histogram(arr, bins=256, range=(0, 255))
    prob = hist / hist.sum()
    return -np.sum([p*log2(p) for p in prob if p > 0])

def hitung_entropi():
    file = filedialog.askopenfilename(
        filetypes=[("Images", "*.jpg *.png")]
    )
    img = Image.open(file)
    r,g,b = img.split()
    Er, Eg, Eb = entropy_channel(r), entropy_channel(g), entropy_channel(b)

    hasil.set(f"Red: {Er:.3f}\nGreen: {Eg:.3f}\nBlue: {Eb:.3f}")

root = tk.Tk()
root.title("Penghitung Entropi RGB")
root.geometry("300x200")

hasil = tk.StringVar()

tk.Button(root, text="Pilih Gambar", command=hitung_entropi).pack(pady=10)
tk.Label(root, textvariable=hasil, font=("Arial", 12)).pack()

root.mainloop()
