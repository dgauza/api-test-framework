from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread

import pytest
import requests

from api_test_framework.api_client import APIClient


@pytest.fixture
def permissions_client():
    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            if self.path != "/admin":
                self.send_error(HTTPStatus.NOT_FOUND)
                return

            status = {
                "Bearer admin": HTTPStatus.OK,
                "Bearer reader": HTTPStatus.FORBIDDEN,
            }.get(self.headers.get("Authorization"), HTTPStatus.UNAUTHORIZED)

            self.send_response(status)
            if status == HTTPStatus.UNAUTHORIZED:
                self.send_header("WWW-Authenticate", "Bearer")
            self.end_headers()

    with ThreadingHTTPServer(("127.0.0.1", 0), Handler) as server:
        thread = Thread(target=server.serve_forever)
        thread.start()
        try:
            with requests.Session() as session:
                yield APIClient(
                    session=session,
                    base_url=f"http://127.0.0.1:{server.server_port}",
                    timeout=2.0,
                )
        finally:
            server.shutdown()
            thread.join()


@pytest.mark.regression
@pytest.mark.parametrize(
    "header_value, expected_status",
    [
        ({}, HTTPStatus.UNAUTHORIZED),
        ({"Authorization": "Bearer unknown"}, HTTPStatus.UNAUTHORIZED),
        ({"Authorization": "Bearer reader"}, HTTPStatus.FORBIDDEN),
        ({"Authorization": "Bearer admin"}, HTTPStatus.OK)
    ],
    ids=["no_header", "unknown_token", "reader", "admin"],
)
def test_local_server_authentication(permissions_client, header_value, expected_status):

    response = permissions_client.get(
        "/admin",
        headers=header_value
    )

    assert response.status_code == expected_status
