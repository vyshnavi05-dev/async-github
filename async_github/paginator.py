class Paginator:
    """
    Async iterator to paginate through API results.
    """

    def __init__(self, api, endpoint: str, params: dict = None):
        self.api = api
        self.endpoint = endpoint
        self.params = params or {}
        self.page = 1

    def __aiter__(self):
        return self

    async def __anext__(self):
        self.params["page"] = self.page
        self.params["per_page"] = 100  # GitHub max per page

        data = await self.api._request("GET", self.endpoint, params=self.params)

        if not data:
            raise StopAsyncIteration

        self.page += 1
        return data
