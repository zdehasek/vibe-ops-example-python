from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def root():
    return {"message": "Hello from FastAPI!", "description": "This is a test deployment."}

@app.get("/up")
async def healthcheck():
    return "OK"

