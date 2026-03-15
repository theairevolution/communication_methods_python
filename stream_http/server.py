from fastapi import FastAPI
from fastapi.responses import StreamingResponse
import time

app = FastAPI()

def generate():
    for i in range(5):
        yield f"chunk {i}\n"
        time.sleep(1)

@app.get("/stream")
def stream():
    return StreamingResponse(generate())