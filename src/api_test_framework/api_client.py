import requests


class APIClient:

    def __init__(
            self,
            session: requests.Session,
            base_url: str,
            timeout: float
    ):
        self._session = session
        self._base_url = base_url.rstrip("/")
        self._timeout = timeout

    def request(
            self, method: str, endpoint: str, **kwargs
    ) -> requests.Response:
        url = f"{self._base_url}/{endpoint.lstrip('/')}"

        kwargs.setdefault("timeout", self._timeout)

        return self._session.request(
            method,
            url,
            **kwargs
        )

    def get(self, endpoint: str, **kwargs):
        return self.request("GET", endpoint, **kwargs)

    def post(self, endpoint: str, **kwargs):
        return self.request("POST", endpoint, **kwargs)

    def put(self, endpoint: str, **kwargs):
        return self.request("PUT", endpoint, **kwargs)

    def patch(self, endpoint: str, **kwargs):
        return self.request("PATCH", endpoint, **kwargs)

    def delete(self, endpoint: str, **kwargs):
        return self.request("DELETE", endpoint, **kwargs)