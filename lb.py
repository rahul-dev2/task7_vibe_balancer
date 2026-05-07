from fastapi import FastAPI
import httpx
# It is used to send HTTP requests to other servers

app = FastAPI()

# Fixed backend server for Part 1
BACKEND_SERVER = "http://127.0.0.1:8001"


@app.get("/")
def home():
    return {"message": "Load Balancer Running on Port 8000"}


@app.get("/work")
async def proxy_work(delay: int = 1):
    # Forward request to backend
    url = f"{BACKEND_SERVER}/work?delay={delay}"

    async with httpx.AsyncClient() as client:
        response = await client.get(url)

    # Return backend response
    return {
        "forwarded_to": BACKEND_SERVER,
        "backend_response": response.json()
    }