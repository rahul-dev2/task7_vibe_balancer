# Task 7 – Scrape Metrics Observation

## Objective
Implemented application-level and system-level metrics in the FastAPI load balancer.

## Features Added
- Total Requests counter
- Active Connections tracker
- Total Errors counter
- CPU Usage Percentage using psutil
- Memory Usage Percentage using psutil
- /metrics endpoint for combined monitoring

##  Testing
- Started server1 (8001), server2 (8002), and load balancer (8000)
- Ran concurrent client.py testing script
- Observed 5 simultaneous active connections
- total_requests reached 5
- total_errors remained 0
- CPU usage fluctuated during load
- Round Robin distributed requests successfully across both backend servers

## Observations
- total_requests increased correctly with each incoming request
- active_connections fluctuated during live traffic and returned to 0 after completion
- total_errors increased when backend requests failed
- CPU Changing Under Load
- When multiple requests were sent simultaneously (client.py with 5 concurrent requests), CPU usage increased compared to idle state.

-     Idle / low activity:
    * CPU ≈ 12.5%
   During concurrent load:
    * CPU ≈ 16.1%

 # During the successful concurrent test:

- total_requests = 5

- active_connections = 5

- total_errors = 0

- CPU usage = 16.1%

- Memory usage = 63.5%

 ### Failed / Error Scenario

During the failed request scenario:

- total_requests = 5

- active_connections = 0

- total_errors = 5

- CPU usage = 12.5%

- Memory usage = 62.7%


## Key Insight
This task demonstrated how observability can be added directly into a load balancer, making it possible to monitor traffic behavior, failures, and hardware health in real time.


## Conclusion
Task 7 successfully demonstrated:
- Load balancing
- Metrics monitoring
- Concurrent request handling
- Real-time system performance observation