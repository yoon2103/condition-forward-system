from fastapi import FastAPI

app = FastAPI(title="condition-forward-system")


@app.get("/")
def root():
    return {"status": "condition-forward alive"}


@app.get("/health")
def health():
    return {"health": "ok"}
