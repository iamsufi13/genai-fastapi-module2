import time
from collections import defaultdict
from fastapi import Request, HTTPException
from app.core.logger import logger

# requests allowed
REQUEST_LIMIT = 10
TIME_WINDOW = 60  # seconds

# in-memory store
client_requests = defaultdict(list)

def rate_limiter(request: Request):
    client_ip = request.client.host
    current_time = time.time()

    # Remove expired timestamps
    client_requests[client_ip] = [
        t for t in client_requests[client_ip]
        if current_time - t < TIME_WINDOW
    ]

    if len(client_requests[client_ip]) >= REQUEST_LIMIT:
        logger.warning(f"Rate limit exceeded for IP: {client_ip}")
        raise HTTPException(
            status_code=429,
            detail="Rate limit exceeded. Please try again later."
        )

    client_requests[client_ip].append(current_time)
