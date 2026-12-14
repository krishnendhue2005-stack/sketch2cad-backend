from fastapi import FastAPI, UploadFile, File

app = FastAPI(title="Sketch-to-CAD Converter API")

@app.get("/")
async def root():
    return {"status": "running"}

@app.post("/upload")
async def upload_file(file: UploadFile = File(...)):
    return {
        "filename": file.filename,
        "message": "File uploaded successfully"
    }
