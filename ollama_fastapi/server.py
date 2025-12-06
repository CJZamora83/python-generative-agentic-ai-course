from fastapi import FastAPI, Body
from ollama import Client

app = FastAPI()

client = Client(
    host="http://localhost:11434",
)

@app.get("/")
def read_root():
    return {"Hello": "World"}

# api server which internally uses Ollama api to interact with our model
@app.post("/chat")
def chat(
        message: str = Body(..., description="The Mensaje")
):
    response = client.chat(model="gemma:2b", messages=[
        { "role": "user", "content": message }
    ])

    return { "response": response.message.content }