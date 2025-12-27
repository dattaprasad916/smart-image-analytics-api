# Smart Image Analytics API

A lightweight REST API for image processing and analytical insights, including grayscale analysis, edge detection, and NDVI-based vegetation health estimation.

## Features
- Image upload and validation
- Grayscale and edge detection analytics
- NDVI computation for vegetation analysis
- Auto-documented API using Swagger

## Tech Stack
- Python
- FastAPI
- OpenCV
- NumPy

## API Endpoint
POST /analyze  
Accepts an image file and returns analytical metrics in JSON format.

## Note
NDVI computation uses simulated NIR channels for non-satellite images and is intended for demonstration purposes.
