import time
from collections import defaultdict

from fastapi import HTTPException, Request, status

#Kept in memory, so limits reset when the server restarts
_hits: dict[str, list[float]] = defaultdict(list)

#Returns a unique key for the client making the request, based on their IP address
def _client_key(request: Request) -> str:
    return request.client.host if request.client else "unknown"


#Limits requests per IP address and route within a time window
def rate_limit(max_requests: int, window_seconds: int = 60):
    async def dependency(request: Request) -> None:
        key = f"{_client_key(request)}:{request.url.path}"
        now = time.monotonic()
        hits = _hits[key]
        cutoff = now - window_seconds
        while hits and hits[0] < cutoff:
            hits.pop(0)
        if len(hits) >= max_requests:
            raise HTTPException(
                status.HTTP_429_TOO_MANY_REQUESTS,
                detail="Too many requests, please try again later.",
            )
        hits.append(now)

    return dependency
