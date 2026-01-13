from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

class TextInput(BaseModel):
    prompt: str

@app.get("/")
def root():
    return {"status": "ok"}

@app.post("/generate")
def generate_3d(data: TextInput):
    return {
        "message": "API works!",
        "prompt": data.prompt
    }
