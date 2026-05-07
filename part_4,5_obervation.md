# Task 5 Observations

## Part 4: Testing

### Test 1: Manual Testing

#### Round Robin:
- Requests were distributed alternately between Server 1 (8001) and Server 2 (8002).
- The pattern followed sequential order:
  - Request 1 → Server 1
  - Request 2 → Server 2
  - Request 3 → Server 1
  - Request 4 → Server 2
- Response times were approximately equal when using the same delay value (delay=3).
- Distribution was balanced, but Round Robin did not consider current server workload.
- Request routing followed a fixed sequential pattern.

### Least Connections:

- First long request (delay=5) was sent to Server1.

- Second short request (delay=1) was automatically sent to Server2 because Server1 was busy.

- Algorithm adapted based on active server load.

- Better for real-world traffic where request times vary.

-   Faster server/free server used sooner
---

### Test 2: Script Testing (5 Concurrent Requests)

#### Round Robin:
- Requests were distributed nearly equally across both servers.
- Example:
  - Server 1 → 3 requests
  - Server 2 → 2 requests
- Total execution time was close to the delay time because requests were handled concurrently.
- The algorithm ensured fairness but ignored real-time server load.
--- Individual Request Results ---
- Request 1 -> server_1 (3.07 sec)
- Request 3 -> server_2 (3.07 sec)
- Request 4 -> server_1 (3.07 sec)
- Request 5 -> server_1 (3.07 sec)
- Request 2 -> server_2 (3.07 sec)
- Total Time Taken: 3.07 sec

#### Least Connections:
- Requests were distributed based on active connection count.
- If one server completed requests faster, new requests were redirected there.
- Distribution became more adaptive under uneven request delays.
- Total time was optimized better when server workloads varied.
- This method was more efficient for real-world traffic patterns.

---

## Part 5: Compare Algorithms

### Round Robin:
- Distribution was generally equal.
- It did not consider server load or active connections.
- Simple and easy to implement.
- Best suited when all servers have similar performance and request times.
- Can become inefficient if one server becomes slower than others.

### Least Connections:
- Distribution adapted dynamically to server load.
- It considered active requests before assigning new traffic.
- Faster or less busy servers could handle more requests.
- Better for handling uneven workloads or variable delays.
- More efficient and practical for real-world systems.

---

## Final Conclusion:
- Round Robin is simple, predictable, and fair for equal servers.
- Least Connections is smarter because it adapts to server workload.
- For static environments, Round Robin works well.
- For dynamic environments with varying traffic, Least Connections performs better.