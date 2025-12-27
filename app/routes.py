from fastapi import APIRouter, UploadFile, File
import cv2
import numpy as np
from app.image_utils import analyze_image
from app.ndvi import compute_ndvi

router = APIRouter()

@router.post("/analyze")
async def analyze_image_api(file: UploadFile = File(...)):
    image_bytes = await file.read()
    np_img = np.frombuffer(image_bytes, np.uint8)
    image = cv2.imdecode(np_img, cv2.IMREAD_COLOR)

    analytics = analyze_image(image)
    ndvi_result = compute_ndvi(image)

    return {**analytics, **ndvi_result}
