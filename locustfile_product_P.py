import csv
import uuid
from pathlib import Path

from locust import HttpUser, between, task
from locust.exception import StopUser


BASE_DIR = Path(__file__).parent

USERS_FILE = BASE_DIR / "locust_vendor_users.csv"
VENDORS_FILE = BASE_DIR / "locust_vendor_ids.csv"


with open(USERS_FILE, "r", encoding="utf-8-sig", newline="") as file:
    users = list(csv.DictReader(file))

with open(VENDORS_FILE, "r", encoding="utf-8-sig", newline="") as file:
    vendors = list(csv.DictReader(file))

users_by_email = {
    user["email"].strip().lower(): user
    for user in users
}

TEST_ACCOUNTS = []

for vendor in vendors:
    email = vendor["email"].strip().lower()

    if email not in users_by_email:
        continue

    account = users_by_email[email]

    TEST_ACCOUNTS.append({
        "email": account["email"],
        "password": account["password"],
        "vendor_id": int(vendor["vendor_id"]),
    })


if not TEST_ACCOUNTS:
    raise ValueError("No matching users and vendors found")


if len(TEST_ACCOUNTS) < 50:
    raise ValueError(
        f"At least 50 matching accounts are required. "
        f"Found: {len(TEST_ACCOUNTS)}"
    )

ACCOUNT_ITERATOR = iter(TEST_ACCOUNTS)


class ProductUser(HttpUser):

    wait_time = between(1, 2)

    def on_start(self):

        try:
            self.account = next(ACCOUNT_ITERATOR)
        except StopIteration:
            self.stop()
            return

        with self.client.post(
            "/api/v1/auth/login",
            json={
                "email": self.account["email"],
                "password": self.account["password"],
            },
            name="POST /api/v1/auth/login [setup]",
            catch_response=True,
        ) as response:

            if response.status_code != 200:
                response.failure(
                    f"Login failed: HTTP {response.status_code}"
                )
                self.stop()
                return

            try:
                data = response.json()
            except ValueError:
                response.failure("Login response is not valid JSON")
                self.stop()
                return

            token = data.get("access_token")

            if not token:
                response.failure("access_token not found")
                self.stop()
                return

            self.token = token
            response.success()

        self.vendor_id = self.account["vendor_id"]

        self.headers = {
            "Authorization": f"Bearer {self.token}"
        }

    @task
    def create_product(self):

        unique_id = uuid.uuid4().hex

        product_data = {
            "name": f"Locust Product {unique_id}",
            "description": "Product created for Locust load testing",
            "price": 1000.0,
            "stock": 10,
        }

        endpoint = f"/api/v1/vendors/{self.vendor_id}/products"

        with self.client.post(
            endpoint,
            json=product_data,
            headers=self.headers,
            name="POST /api/v1/vendors/{vendor_id}/products",
            catch_response=True,
        ) as response:

            if response.status_code != 201:
                response.failure(
                    f"Product creation failed: HTTP {response.status_code}"
                )
                return

            response.success()
