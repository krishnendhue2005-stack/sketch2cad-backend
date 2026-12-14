from fastapi import FastAPI, UploadFile, File
import os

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

    return {
        "filename": file.filename,
        "saved_to": file_path
    }
