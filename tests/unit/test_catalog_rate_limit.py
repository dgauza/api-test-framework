from http import HTTPStatus

import httpx
import pytest

BASE_URL = "https://catalog.example.test"
ITEM_PATH = "/catalog/items/42"
RETRY_AFTER_SECONDS = 2


async def get_with_one_retry(client, path, wait):
    response = await client.get(path)
    if response.status_code != HTTPStatus.TOO_MANY_REQUESTS:
        return response

    retry_after = response.headers.get("Retry-After", "")
    if not (retry_after.isascii() and retry_after.isdecimal()):
        return response

    await wait(int(retry_after))
    return await client.get(path)

def catalog_response(status, body):
    headers = {}
    if status == HTTPStatus.TOO_MANY_REQUESTS:
        headers["Retry-After"] = str(RETRY_AFTER_SECONDS)
    return httpx.Response(status, headers=headers, json=body)


@pytest.mark.asyncio
@pytest.mark.parametrize(
    ("second_status", "second_body"),
    [
        pytest.param(
            HTTPStatus.OK,
            {"id": 42, "name": "Keyboard"},
            id="429-then-200",
        ),
        pytest.param(
            HTTPStatus.TOO_MANY_REQUESTS,
            {"error": "rate limit exceeded"},
            id="429-then-429",
        ),
    ],
)
async def test_get_with_one_retry_after_rate_limit(
    respx_mock, second_status, second_body
):
    route = respx_mock.get(f"{BASE_URL}{ITEM_PATH}").mock(
        side_effect=[
            catalog_response(
                HTTPStatus.TOO_MANY_REQUESTS, {"error": "rate limit exceeded"}
            ),
            catalog_response(second_status, second_body),
        ]
    )
    waits = []

    async def wait(seconds):
        waits.append(seconds)

    async with httpx.AsyncClient(base_url=BASE_URL) as client:
        response = await get_with_one_retry(client, ITEM_PATH, wait)

    assert response.status_code == second_status
    assert response.json() == second_body
    assert waits == [RETRY_AFTER_SECONDS]
    assert route.call_count == 2
    for call in route.calls:
        if call.response.status_code == HTTPStatus.TOO_MANY_REQUESTS:
            assert call.response.headers["Retry-After"] == "2"
