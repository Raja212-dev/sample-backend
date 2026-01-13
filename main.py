from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Hello World from Tigma AWS"}

@app.get("/health")
def health():
    return {"status": "ok"}
