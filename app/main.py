from fastapi import FastAPI

app = FastAPI(
    title="Employee Cloud API",
    version="1.0.0"
)

@app.get("/")
def home():
    return {
        "message": "Employee Cloud API is running"
    }

@app.get("/health")
def health():
    return {"status": "healthy"}