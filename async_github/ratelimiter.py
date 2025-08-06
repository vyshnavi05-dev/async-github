import time
import asyncio
from functools import wraps

# This stores token info per function
_token_buckets = {}

def limits(calls: int, period: float):
    """
    Decorator to limit the number of calls to a function over a time period.
    Implements a simple token bucket algorithm in memory.
    """
    def decorator(func):
        bucket_key = f"{func.__module__}.{func.__name__}"

        _token_buckets[bucket_key] = {
            "tokens": calls,
            "last_reset": time.time()
        }

        @wraps(func)
        async def wrapper(*args, **kwargs):
            bucket = _token_buckets[bucket_key]
            now = time.time()

            if now - bucket["last_reset"] > period:
                # Refill tokens
                bucket["tokens"] = calls
                bucket["last_reset"] = now

            if bucket["tokens"] <= 0:
                sleep_time = period - (now - bucket["last_reset"])
                print(f"Rate limit reached, sleeping for {sleep_time:.2f} seconds")
                await asyncio.sleep(max(0, sleep_time))
                bucket["tokens"] = calls
                bucket["last_reset"] = time.time()

            bucket["tokens"] -= 1
            return await func(*args, **kwargs)

        return wrapper
    return decorator
