import requests

# Backend application URLs
backend_urls = [
    "http://127.0.0.1:8001",
    "http://127.0.0.1:8002",
    "http://127.0.0.1:8003",
    "http://127.0.0.1:8004",
    "http://127.0.0.1:8005"
]

# Send GET requests to all five applications
for url in backend_urls:

    try:
        response = requests.get(
            f"{url}/health",
            timeout=5
        )

        print(response.status_code)
        print(response.json())

    except requests.exceptions.RequestException as error:
        print(f"Unable to connect to {url}: {error}")