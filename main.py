from fastapi import FastAPI
from fastapi.responses import PlainTextResponse

app = FastAPI(title="WeDigital FastAPI example")


@app.get("/", response_class=PlainTextResponse)
def home():
    return "FastAPI is running on WeDigital."


@app.get("/health")
def health():
    return {"status": "ok", "framework": "FastAPI"}
