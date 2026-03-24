import requests
from models.customer import Customer

FLASK_URL = "http://mock-server:5000/api/customers"

def fetch_all_customers():

    page = 1
    limit = 10

    all_customers = []

    while True:

        response = requests.get(
            FLASK_URL,
            params={"page": page, "limit": limit}
        )

        data = response.json()

        customers = data["data"]

        if not customers:
            break

        all_customers.extend(customers)

        if len(all_customers) >= data["total"]:
            break

        page += 1

    return all_customers