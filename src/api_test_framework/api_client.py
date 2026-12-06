import logging
from time import perf_counter
from typing import Any

import requests

logger = logging.getLogger(__name__)


class APIClient:

    def __init__(
            self,
            session: requests.Session,
            base_url: str,
            timeout: float
    ) -> None:
        self._session = session
        self._base_url = base_url.rstrip("/")
        self._timeout = timeout


    def request(
            self, method: str, endpoint: str, **kwargs: Any
    ) -> requests.Response:
        url = f"{self._base_url}/{endpoint.lstrip('/')}"

        kwargs.setdefault("timeout", self._timeout)

        logger.debug(
            "Sending HTTP request: %s",
            method
        )

        start_time = perf_counter()

        try:
            response = self._session.request(
                method,
                url,
                **kwargs
            )

        except requests.exceptions.RequestException as error:
            duration_ms = (perf_counter() - start_time) * 1000

            logger.error(
                "HTTP %s | Error: %s | Duration: %.2f ms",
                method,
                type(error).__name__,
                duration_ms
            )

            raise

        duration_ms = (perf_counter() - start_time) * 1000

        logger.info(
            "HTTP %s | Status: %s | Duration: %.2f ms",
            method,
            response.status_code,
            duration_ms
        )

        return response

    def get(self, endpoint: str, **kwargs: Any) -> requests.Response:
        return self.request("GET", endpoint, **kwargs)

    def post(self, endpoint: str, **kwargs: Any) -> requests.Response:
        return self.request("POST", endpoint, **kwargs)

    def put(self, endpoint: str, **kwargs: Any) -> requests.Response:
        return self.request("PUT", endpoint, **kwargs)

    def patch(self, endpoint: str, **kwargs: Any) -> requests.Response:
        return self.request("PATCH", endpoint, **kwargs)

    def delete(self, endpoint: str, **kwargs: Any) -> requests.Response:
        return self.request("DELETE", endpoint, **kwargs)