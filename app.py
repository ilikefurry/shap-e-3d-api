from fastapi import FastAPI
from pydantic import BaseModel
import subprocess
import uuid
import os

app = FastAPI()

class TextInput(BaseModel):
    prompt: str

@app.post("/generate")
def generate_3d(data: TextInput):
    uid = str(uuid.uuid4())
    output_dir = f"outputs/{uid}"
    os.makedirs(output_dir, exist_ok=True)

    subprocess.run([
        "python", "sample_text_to_3d.py",
        "--prompt", data.prompt,
        "--output_dir", output_dir
    ])

    return {
        "message": "3D model generated",
        "output_path": output_dir
    }
