import json
import os
from http import HTTPStatus
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from threading import Thread
from uuid import uuid4

import psycopg
import pytest
import requests

from api_test_framework.api_client import APIClient
from testcontainers.community.postgres import PostgresContainer


@pytest.fixture(scope="module")
def postgres_dsn():
    if os.getenv("RUN_CONTAINER_TESTS") != "1":
        pytest.skip("Set RUN_CONTAINER_TESTS=1 to run container tests")

    with PostgresContainer("postgres:17", driver=None) as postgres:
        yield postgres.get_connection_url()

@pytest.fixture
def postgres_api(postgres_dsn):
    dsn = postgres_dsn
    if not dsn:
        pytest.skip("Set TEST_POSTGRES_DSN to run the PostgreSQL test")

    with psycopg.connect(dsn) as db:
        db.execute("""
                   CREATE TABLE IF NOT EXISTS lesson18_users (
                                                                 id INTEGER GENERATED ALWAYS AS IDENTITY PRIMARY KEY,
                                                                 name TEXT NOT NULL,
                                                                 username TEXT NOT NULL,
                                                                 email TEXT NOT NULL UNIQUE
                   )
                   """)

    class Handler(BaseHTTPRequestHandler):
        def do_POST(self):
            if self.path != "/users":
                self.send_error(HTTPStatus.NOT_FOUND)
                return

            payload = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
            with psycopg.connect(dsn) as db:
                row = db.execute(
                    "INSERT INTO lesson18_users (name, username, email) "
                    "VALUES (%s, %s, %s) RETURNING id",
                    (payload["name"], payload["username"], payload["email"]),
                ).fetchone()

            body = json.dumps({"id": row[0]}).encode("utf-8")
            self.send_response(HTTPStatus.CREATED)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(body)))
            self.end_headers()
            self.wfile.write(body)

    with ThreadingHTTPServer(("127.0.0.1", 0), Handler) as server:
        thread = Thread(target=server.serve_forever)
        thread.start()
        try:
            with requests.Session() as session:
                url = f"http://127.0.0.1:{server.server_port}"
                yield APIClient(session=session, base_url=url, timeout=5.0), dsn
        finally:
            server.shutdown()
            thread.join()

def test_create_user_persists_in_postgres(postgres_api, user_payload_factory):

    # Arrange
    client, dsn = postgres_api
    overrides = {"email": f"lesson18-{uuid4().hex}@example.com"}
    payload = user_payload_factory(**overrides)
    expected_payload = payload.copy()

    try:
        # Act
        response = client.post("/users", json=payload)

        # Assert
        assert response.status_code == HTTPStatus.CREATED
        user_id = response.json()["id"]

        with psycopg.connect(dsn) as db:
            row = db.execute(
                "SELECT name, username, email FROM lesson18_users WHERE id = %s",
                (user_id,),
            ).fetchone()

        assert row is not None, f"User {user_id} not found in database"
        assert row == (
            expected_payload["name"],
            expected_payload["username"],
            expected_payload["email"],
        )
    finally:
        # Cleanup: runs even when an assertion fails
        with psycopg.connect(dsn) as db:
            db.execute(
                "DELETE FROM lesson18_users WHERE email = %s",
                (expected_payload["email"],),
            )