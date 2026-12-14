from fastapi import FastAPI, UploadFile, File
import os
import cv2
import numpy as np

app = FastAPI(title="Sketch-to-CAD Converter API")

UPLOAD_FOLDER = "uploads"
os.makedirs(UPLOAD_FOLDER, exist_ok=True)


@app.get("/")
async def root():
    return {"status": "running"}


@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):

    file_path = os.path.join(
        UPLOAD_FOLDER,
        file.filename
    )

    with open(file_path, "wb") as f:
        contents = await file.read()
        f.write(contents)

    image = cv2.imread(file_path)

    if image is None:
        return {
            "error": "Could not read image"
        }

    height, width = image.shape[:2]

    return {
        "filename": file.filename,
        "width": width,
        "height": height,
        "message": "Image loaded successfully"
    }
