import os
import numpy as np
import matplotlib.pyplot as plt
from PIL import Image, ImageOps, ImageFilter
from skimage.metrics import structural_similarity as compare_ssim

def preprocess(image_path: str) -> np.ndarray:
    img = Image.open(image_path).convert('L') 
    img = img.resize((300, 300))
    img = ImageOps.equalize(img)
    img = img.point(lambda p: 255 if p > 128 else 0)
    img = img.filter(ImageFilter.FIND_EDGES)
    return np.array(img)

def verifier_empreinte(image_test_path, image_ref_path):
    img1 = preprocess(image_test_path)
    img2 = preprocess(image_ref_path)
    similarity = compare_ssim(img1, img2, data_range=255)
    seuil = 0.75
    if similarity >= seuil:
        resultat = "ACCEPTÉE"
    else:
        resultat = "REJETÉE"
    print(f"SSIM: {similarity:.4f}") 
    print(f"Décision: {resultat}")


verifier_empreinte("empreinte1.jpg", "empreinte2.jpg")