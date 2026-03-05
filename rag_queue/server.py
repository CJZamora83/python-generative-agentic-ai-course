from fastapi import FastAPI

app = FastAPI()

@app.get("/")
async def root():
    return {"status": "Server is up and running!"}