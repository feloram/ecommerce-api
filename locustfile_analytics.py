from locust import HttpUser, between, task


class AnalyticsUser(HttpUser):

    wait_time = between(1, 2)

    # تست endpoint خلاصه آماری محصولات
    @task(1)
    def view_catalog_summary(self):
        self.client.get(
            "/api/v1/analytics/catalog-summary",
            name="GET /api/v1/analytics/catalog-summary",
        )

    # تست endpoint محصولات پرفروش
    @task(1)
    def view_top_products(self):
        self.client.get(
            "/api/v1/analytics/top-products?limit=10",
            name="GET /api/v1/analytics/top-products",
        )
