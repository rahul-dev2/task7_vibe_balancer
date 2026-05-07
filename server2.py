from fastapi import FastAPI
import asyncio
from datetime import datetime

app = FastAPI()

SERVER_NAME = "server_2"


@app.get("/")
def home():
    return {"message": f"Hello from {SERVER_NAME}"}


@app.get("/work")
async def work(delay: int = 1):
    await asyncio.sleep(delay)

    return {
        "server": SERVER_NAME,
        "delay": delay,
        "status": "completed"
    }


@app.get("/info")
def info():
    return {
        "server": SERVER_NAME,
        "time": str(datetime.now())
    }