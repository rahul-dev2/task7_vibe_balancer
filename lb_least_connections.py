from fastapi import FastAPI
import httpx

app = FastAPI()

# Backend servers
servers = [
    "http://127.0.0.1:8001",
    "http://127.0.0.1:8002"
]

# Active connection tracker
active_connections = {
    "http://127.0.0.1:8001": 0,
    "http://127.0.0.1:8002": 0
}


@app.get("/")
def home():
    return {"message": " Load Balancer Running on Port 8000"}


@app.get("/work")
async def proxy_work(delay: int = 1):

    # Pick server with least active connections
    min_connections = min(active_connections.values())

    # Get all servers with minimum connections
    least_loaded_servers = [
        server for server in servers
        if active_connections[server] == min_connections
    ]

    # Choose first available among least loaded
    selected_server = least_loaded_servers[0]

    # Increase count
    active_connections[selected_server] += 1

    try:
        # Forward request
        url = f"{selected_server}/work?delay={delay}"

        async with httpx.AsyncClient(timeout=15.0) as client:
            response = await client.get(url)

        return {
            "algorithm": "Least Connections",
            "forwarded_to": selected_server,
            "active_connections": active_connections,
            "backend_response": response.json()
        }

    finally:
        # Decrease count after completion
        active_connections[selected_server] -= 1