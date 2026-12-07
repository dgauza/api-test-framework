from locust import HttpUser, between, task


class CatalogUser(HttpUser):
    wait_time = between(0.2, 0.5)

    @task
    def get_catalog_item(self):
        with self.client.get("/catalog/items/42", catch_response=True) as response:
            if response.status_code != 200:
                response.failure(f"Expected HTTP 200, got {response.status_code}")