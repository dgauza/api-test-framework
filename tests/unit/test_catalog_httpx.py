import asyncio
from http import HTTPStatus

import httpx
import pytest


@pytest.mark.regression
@pytest.mark.asyncio
async def test_catalog_responses(respx_mock):
    base_url = "https://catalog.example.test"

    catalog_ok = respx_mock.get(f"{base_url}/catalog/items/42").mock(
        return_value=httpx.Response(
            HTTPStatus.OK,
            json={"id": 42, "name": "Keyboard"},
        )
    )

    catalog_unavailable = respx_mock.get(f"{base_url}/catalog/items/43").mock(
        return_value=httpx.Response(
            HTTPStatus.SERVICE_UNAVAILABLE,
            json={"error": "catalog unavailable"})
    )

    async with httpx.AsyncClient(base_url=base_url) as client:
        ok, unavailable = await asyncio.gather(
            client.get("/catalog/items/42"),
            client.get("/catalog/items/43"),
        )

    assert ok.status_code == HTTPStatus.OK
    assert unavailable.status_code == HTTPStatus.SERVICE_UNAVAILABLE
    assert ok.json() == {"id": 42, "name": "Keyboard"}
    assert unavailable.json() == {"error": "catalog unavailable"}
    assert catalog_ok.call_count == 1
    assert catalog_unavailable.call_count == 1
