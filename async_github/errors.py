class APIError(Exception):
    """Base class for all GitHub API related errors."""
    pass

class NotFoundError(APIError):
    """Raised when a requested resource is not found (404)."""
    pass

class RateLimitError(APIError):
    """Raised when the rate limit is exceeded (429)."""
    pass

class ServerError(APIError):
    """Raised on server-side errors (5xx)."""
    pass
