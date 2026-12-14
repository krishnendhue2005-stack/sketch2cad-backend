from fastapi import FastAPI

app = FastAPI(title="Sketch-to-CAD Converter API")


@app.get("/")
async def root():
    return {"status": "running"}
