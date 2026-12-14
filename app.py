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
        f.write(await file.read())

    image = cv2.imread(file_path)

    if image is None:
        return {"error": "Could not read image"}

    gray = cv2.cvtColor(
        image,
        cv2.COLOR_BGR2GRAY
    )

    edges = cv2.Canny(
        gray,
        50,
        150
    )

    lines = cv2.HoughLinesP(
        edges,
        1,
        np.pi / 180,
        threshold=30,
        minLineLength=20,
        maxLineGap=10
    )

    line_count = 0

    if lines is not None:
        line_count = len(lines)

    return {
        "filename": file.filename,
        "lines_detected": line_count
    }
