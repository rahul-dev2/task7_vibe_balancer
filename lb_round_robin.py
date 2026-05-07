from fastapi import FastAPI
import httpx

app = FastAPI()

# Backend servers
servers = [
    "http://127.0.0.1:8001",
    "http://127.0.0.1:8002"
]

# Round Robin pointer
current_index = 0


@app.get("/")
def home():
    return {"message": " Load Balancer Running on Port 8000"}


@app.get("/work")
async def proxy_work(delay: int = 1):
    global current_index

    # Select server
    selected_server = servers[current_index]

    # Move pointer to next server
    current_index = (current_index + 1) % len(servers)

    # Forward request
    url = f"{selected_server}/work?delay={delay}"

    async with httpx.AsyncClient(timeout=15.0) as client:
        response = await client.get(url)

    return {
        "algorithm": "Round Robin",
        "forwarded_to": selected_server,
        "backend_response": response.json()
    }