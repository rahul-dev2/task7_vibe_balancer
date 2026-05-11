import requests
import concurrent.futures
import time

URL = "http://127.0.0.1:8000/work?delay=10"


def send_request(request_id):
    start = time.perf_counter()

    response = requests.get(URL)

    end = time.perf_counter()

    data = response.json()

    return {
        "request_id": request_id,
        "server": data["backend_response"]["server"] if "backend_response" in data else "ERROR",
        "time_taken": round(end - start, 2)
    }


def main():
    total_start = time.perf_counter()

    results = []

    with concurrent.futures.ThreadPoolExecutor(max_workers=5) as executor:
        futures = [executor.submit(send_request, i) for i in range(1, 6)]

        for future in concurrent.futures.as_completed(futures):
            results.append(future.result())

    total_end = time.perf_counter()

    print("\n--- Individual Request Results ---")
    for result in results:
        print(
            f"Request {result['request_id']} -> {result['server']} "
            f"({result['time_taken']} sec)"
        )

    server_count = {}
    for result in results:
        server = result["server"]
        server_count[server] = server_count.get(server, 0) + 1

    print("\n--- Distribution Across Servers ---")
    for server, count in server_count.items():
        print(f"{server}: {count} requests")

    print(f"\nTotal Time Taken: {round(total_end - total_start, 2)} sec")


if __name__ == "__main__":
    main()