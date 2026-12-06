from http import HTTPStatus
from typing import Annotated

import pytest
import schemathesis
from fastapi import FastAPI, Query
from hypothesis import given, settings
from pydantic import BaseModel

app = FastAPI()


class OrderTotal(BaseModel):
    total_cents: int


@app.get("/orders/total")
def get_order_total(quantity: Annotated[int, Query(ge=1, le=20)]) -> OrderTotal:
    return OrderTotal(total_cents=quantity * 700)


schema = schemathesis.openapi.from_asgi("/openapi.json", app)
order_total_cases = schema["/orders/total"]["GET"].as_strategy()


@pytest.mark.regression
@settings(max_examples=10)
@given(case=order_total_cases)
def test_order_total_matches_quantity(case):
    response = case.call_and_validate()
    quantity = int(case.query["quantity"])

    # Dopisz asercje dla statusu i wartości total_cents.
    assert response.status_code == HTTPStatus.OK
    assert response.json()["total_cents"] == quantity * 700