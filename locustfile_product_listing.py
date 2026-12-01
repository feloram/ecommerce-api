import random

from locust import HttpUser, between, task


class ProductListingUser(HttpUser):
    wait_time = between(1, 2)

    @task(5)
    def list_default_products(self):
        self._get_products(
            "/api/v1/products?page=1&page_size=20",
            "GET /api/v1/products [default]",
        )

    @task(2)
    def filter_by_price(self):
        self._get_products(
            "/api/v1/products?page=1&page_size=20&min_price=100&max_price=10000",
            "GET /api/v1/products [price]",
        )

    @task(2)
    def search_products(self):
        term = random.choice(["test", "phone", "book", "Locust"])
        self._get_products(
            f"/api/v1/products?page=1&page_size=20&search={term}",
            "GET /api/v1/products [search]",
        )

    @task(2)
    def sort_by_price(self):
        direction = random.choice(["price_asc", "price_desc"])
        self._get_products(
            f"/api/v1/products?page=1&page_size=20&sort_by={direction}",
            "GET /api/v1/products [price sort]",
        )

    @task(1)
    def filter_by_rating(self):
        self._get_products(
            "/api/v1/products?page=1&page_size=20&min_rating=3",
            "GET /api/v1/products [rating]",
        )

    @task(1)
    def filter_by_city(self):
        self._get_products(
            "/api/v1/products?page=1&page_size=20&city=Berlin",
            "GET /api/v1/products [city]",
        )

    @task(1)
    def sort_by_sales(self):
        self._get_products(
            "/api/v1/products?page=1&page_size=20&sort_by=sales_desc",
            "GET /api/v1/products [sales sort]",
        )

    def _get_products(self, path: str, request_name: str):
        with self.client.get(
            path,
            name=request_name,
            catch_response=True,
        ) as response:
            if response.status_code != 200:
                response.failure(f"Expected HTTP 200, got {response.status_code}")
                return

            try:
                products = response.json()
            except ValueError:
                response.failure("Response is not valid JSON")
                return

            if not isinstance(products, list):
                response.failure("Expected a JSON list of products")
                return

            if len(products) > 20:
                response.failure("Page contains more than 20 products")
                return

            response.success()
