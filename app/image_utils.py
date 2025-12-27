import cv2
import numpy as np

def analyze_image(image):
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)
    edges = cv2.Canny(gray, 100, 200)

    return {
        "image_height": image.shape[0],
        "image_width": image.shape[1],
        "mean_intensity": float(np.mean(gray)),
        "edge_pixel_count": int(np.sum(edges > 0))
    }
