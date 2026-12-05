import asyncio
import json
from http import HTTPStatus

import httpx
import pytest


@pytest.fixture
def orders_transport():
    orders = []
    orders_by_key = {}
    visible_orders = []
    lock = asyncio.Lock()

    async def handle(request):
        if request.url.path != "/orders":
            return httpx.Response(404)

        if request.method == "POST":
            key = request.headers["Idempotency-Key"]

            async with lock:
                if key not in orders_by_key:
                    await asyncio.sleep(0)  # Daj drugiej korutynie czas na start.
                    order = {
                        "id": len(orders) + 1,
                        "item_id": json.loads(request.content)["item_id"],
                    }
                    orders.append(order)
                    orders_by_key[key] = order

                return httpx.Response(202, json=orders_by_key[key])

        if request.method == "GET":
            snapshot = visible_orders.copy()
            visible_orders[:] = orders  # Zapis będzie widoczny od kolejnego odczytu.
            return httpx.Response(200, json=snapshot)

        return httpx.Response(405)

    return httpx.MockTransport(handle)


@pytest.mark.regression
@pytest.mark.asyncio
async def test_order_idempotency(orders_transport):
    # Arrange
    payload = {"item_id": 42}
    headers = {"Idempotency-Key": "order-42"}

    async with httpx.AsyncClient(
            base_url="https://orders.example.test",
            transport=orders_transport,
    ) as client:
        # Act
        first, second = await asyncio.gather(
            client.post("/orders", json=payload, headers=headers),
            client.post("/orders", json=payload, headers=headers),
        )

        assert first.status_code == HTTPStatus.ACCEPTED
        assert second.status_code == HTTPStatus.ACCEPTED
        assert first.json()["id"] == second.json()["id"]

        # First read still sees the old snapshot: the write is not visible yet
        first_read = await client.get("/orders")

        assert first_read.status_code == 200
        assert first_read.json() == []

        # Poll until the write becomes visible (at most 3 attempts)
        orders = []
        for _ in range(3):
            read = await client.get("/orders")
            assert read.status_code == HTTPStatus.OK
            orders = read.json()
            if orders:
                break

        assert orders == [{"id": first.json()["id"], "item_id": 42}]
