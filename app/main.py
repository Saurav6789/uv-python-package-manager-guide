from fastapi import FastAPI

app = FastAPI()


@app.get("/")
def read_root():
    return {"Hello": "uv-powered FastAPI!"}


@app.get("/health")
def health():
    return {"status": "ok"}
