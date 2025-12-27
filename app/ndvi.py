import numpy as np

def compute_ndvi(image):
    red = image[:, :, 2].astype(float)
    nir = image[:, :, 1].astype(float)  # simulated NIR

    ndvi = (nir - red) / (nir + red + 1e-6)
    mean_ndvi = float(np.mean(ndvi))

    if mean_ndvi < 0:
        health = "No vegetation"
    elif mean_ndvi < 0.2:
        health = "Poor vegetation"
    elif mean_ndvi < 0.5:
        health = "Moderate vegetation"
    else:
        health = "Healthy vegetation"

    return {
        "ndvi_mean": round(mean_ndvi, 3),
        "vegetation_health": health
    }
