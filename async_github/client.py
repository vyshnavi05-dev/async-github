import aiohttp
import asyncio
from typing import AsyncGenerator
from dataclasses import dataclass
from .ratelimiter import limits
from .errors import NotFoundError, RateLimitError
from .paginator import Paginator


@dataclass
class RateLimit:
    remaining: int
    reset: float

class GitHubAPI:
    BASE_URL = "https://api.github.com"

    def __init__(self, token: str):
        self.token = token
        self.rate_limit = RateLimit(5000, 0)  # Default limit
        self.session = None

    async def __aenter__(self):
        self.session = aiohttp.ClientSession(
            headers={"Authorization": f"Bearer {self.token}"}
        )
        return self

    async def __aexit__(self, exc_type, exc_val, exc_tb):
        await self.session.close()

    @limits(calls=5000, period=3600)
    async def _request(self, method: str, endpoint: str, **kwargs):
        url = f"{self.BASE_URL}/{endpoint}"
        async with self.session.request(method, url, **kwargs) as response:
            # Update rate limits
            self.rate_limit = RateLimit(
                remaining=int(response.headers.get("X-RateLimit-Remaining", 5000)),
                reset=float(response.headers.get("X-RateLimit-Reset", 0))
            )

            if response.status == 404:
                raise NotFoundError("User not found")
            if response.status == 429:
                raise RateLimitError("Rate limit exceeded")

            response.raise_for_status()
            return await response.json()

    async def get_user(self, username: str) -> dict:
        return await self._request("GET", f"users/{username}")
    async def get_repos(self, username: str):
        """
        Async generator for paginated user repositories.

        Args:
            username: GitHub username

        Yields:
            Repository dictionaries
        """
        async for page in Paginator(self, f"users/{username}/repos"):
            for repo in page:
                yield repo

