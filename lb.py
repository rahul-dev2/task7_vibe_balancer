from fastapi import FastAPI
import httpx
import psutil
# It is used to send HTTP requests to other servers

app = FastAPI()

# Fixed backend server for Part 1
BACKEND_SERVER = "http://127.0.0.1:8001"

# Application metrics
total_requests = 0
active_connections = 0
total_errors = 0


@app.get("/")
def home():
    return {"message": "Load Balancer Running on Port 8000"}

@app.get("/work")
async def proxy_work(delay: int = 1):
    global total_requests, active_connections, total_errors

    # Track request start
    total_requests += 1
    active_connections += 1

    try:
        # Forward request to backend
        url = f"{BACKEND_SERVER}/work?delay={delay}"

        async with httpx.AsyncClient() as client:
            response = await client.get(url)

        return {
            "forwarded_to": BACKEND_SERVER,
            "backend_response": response.json()
        }

    except Exception as e:
        total_errors += 1
        return {"error": str(e)}

    finally:
        active_connections -= 1


@app.get("/metrics")
def metrics():
    return {
        "application": {
            "total_requests": total_requests,
            "active_connections": active_connections,
            "total_errors": total_errors
        },
        "system": {
            "cpu_usage_percent": psutil.cpu_percent(interval=1),
            "memory_usage_percent": psutil.virtual_memory().percent
        }
    }