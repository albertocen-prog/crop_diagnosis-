from fastapi import FastAPI

app = FastAPI(title="Crop Diagnosis API", version="1.0.0")

@app.get("/health")
def health() -> dict[str, str]:
    return {"status": "ok"}
