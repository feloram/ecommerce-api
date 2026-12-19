
import os

from locust import HttpUser, task, tag, between


VENDOR_ID = os.getenv("LOCUST_VENDOR_ID", "1")
PRODUCT_ID = os.getenv("LOCUST_PRODUCT_ID", "1")

CITY = os.getenv("LOCUST_CITY", "").strip()

MIN_PRICE = os.getenv("LOCUST_MIN_PRICE", "0")
MAX_PRICE = os.getenv("LOCUST_MAX_PRICE", "1000000000")

SEARCH_TERM = os.getenv("LOCUST_SEARCH", "عسل")


class ProductListingUser(HttpUser):

    wait_time = between(1, 2)

    # 1. دریافت لیست محصولات
    @tag("listing")
    @task(5)
    def get_products(self):
        self.client.get(
            "/api/v1/products",
            params={
                "page": 1,
                "page_size": 20,
            },
            name="GET products - pagination",
        )

    # 2. فیلتر قیمت و امتیاز
    @tag("filters")
    @task(3)
    def filter_products(self):
        self.client.get(
            "/api/v1/products",
            params={
                "min_price": MIN_PRICE,
                "max_price": MAX_PRICE,
                "min_rating": 4,
                "page": 1,
                "page_size": 20,
            },
            name="GET products - price and rating filters",
        )

    # 3. فیلتر شهر
    @tag("city")
    @task(2)
    def filter_by_city(self):
        if not CITY:
            return

        self.client.get(
            "/api/v1/products",
            params={
                "city": CITY,
                "page": 1,
                "page_size": 20,
            },
            name="GET products - city filter",
        )

    # 4. سرچ متنی
    @tag("search")
    @task(3)
    def search_products(self):
        self.client.get(
            "/api/v1/products",
            params={
                "search": SEARCH_TERM,
                "page": 1,
                "page_size": 20,
            },
            name="GET products - text search",
        )

    # 5. مرتب‌سازی بر اساس قیمت
    @tag("sorting")
    @task(2)
    def sort_by_price(self):
        self.client.get(
            "/api/v1/products",
            params={
                "sort_by": "price_asc",
                "page": 1,
                "page_size": 20,
            },
            name="GET products - sort by price",
        )

    # 6. مرتب‌سازی بر اساس تعداد فروش
    @tag("sorting")
    @task(2)
    def sort_by_sales(self):
        self.client.get(
            "/api/v1/products",
            params={
                "sort_by": "sales_desc",
                "page": 1,
                "page_size": 20,
            },
            name="GET products - sort by sales",
        )

    # 7. دریافت اطلاعات غرفه
    @tag("vendor")
    @task(2)
    def get_vendor(self):
        self.client.get(
            f"/api/v1/vendors/{VENDOR_ID}",
            name="GET vendor details",
        )

    # 8. دریافت محصولات یک غرفه
    @tag("vendor")
    @task(3)
    def get_vendor_products(self):
        self.client.get(
            f"/api/v1/vendors/{VENDOR_ID}/products",
            params={
                "page": 1,
                "page_size": 20,
            },
            name="GET vendor products",
        )

    # 9. دریافت اطلاعات یک محصول
    @tag("detail")
    @task(2)
    def get_product_details(self):
        self.client.get(
            f"/api/v1/products/{PRODUCT_ID}",
            name="GET product details",
        )
