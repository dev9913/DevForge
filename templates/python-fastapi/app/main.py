from fastapi import FastAPI

app = FastAPI(title="DevForge Python API")


@app.get("/health")
def health():
    return {"status": "ok"}
