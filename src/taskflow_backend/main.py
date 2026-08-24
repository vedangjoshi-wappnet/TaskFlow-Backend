from fastapi import FastAPI

app = FastAPI(
    title="TaskFlow Backend",
    version="1.0.0"
)

@app.get("/")
async def root():
    return {"message": "TaskFlow API is running"}