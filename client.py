import os
import sys

import requests


def get_base_url(service_name: str, default_port: int) -> str:
    env_prefix = service_name.upper()
    port = os.getenv(f"{env_prefix}_PORT", str(default_port))
    return os.getenv(f"{env_prefix}_URL", f"http://127.0.0.1:{port}").rstrip("/")


SERVICES = [
    {
        "name": "app1",
        "url": get_base_url("app1", 8001),
        "endpoint": "/add",
        "payload": {"a": 10, "b": 5},
        "expected": {"service": "app1", "result": 15},
    },
    {
        "name": "app2",
        "url": get_base_url("app2", 8002),
        "endpoint": "/subtract",
        "payload": {"a": 10, "b": 5},
        "expected": {"service": "app2", "result": 5},
    },
    {
        "name": "app3",
        "url": get_base_url("app3", 8003),
        "endpoint": "/multiply",
        "payload": {"a": 10, "b": 5},
        "expected": {"service": "app3", "result": 50},
    },
    {
        "name": "app4",
        "url": get_base_url("app4", 8004),
        "endpoint": "/calculate",
        "payload": {"a": 10, "b": 5},
        "expected": {"service": "app4", "addition": 15, "subtraction": 5},
    },
    {
        "name": "app5",
        "url": get_base_url("app5", 8005),
        "endpoint": "/calculate",
        "payload": {"a": 10, "b": 5},
        "expected": {
            "service": "app5",
            "addition": 15,
            "subtraction": 5,
            "multiplication": 50,
        },
    },
]


def main() -> int:
    failed = False

    for service in SERVICES:
        name = service["name"]
        url = service["url"]
        endpoint = service["endpoint"]
        payload = service["payload"]
        expected = service["expected"]

        try:
            health_response = requests.get(f"{url}/health", timeout=5)
            health_body = health_response.json()
            print(f"[{name}] GET /health -> {health_response.status_code} {health_body}")
            health_response.raise_for_status()
            if health_body.get("database") != "connected":
                print(f"[{name}] ERROR: database is not connected: {health_body}")
                failed = True
                continue

            post_response = requests.post(f"{url}{endpoint}", json=payload, timeout=5)
            body = post_response.json()
            print(f"[{name}] POST {endpoint} {payload} -> {post_response.status_code} {body}")
            post_response.raise_for_status()

            record_id = body.get("id")
            if not isinstance(record_id, str) or not record_id:
                print(f"[{name}] ERROR: missing persisted record id in {body}")
                failed = True

            for key, value in expected.items():
                if body.get(key) != value:
                    print(f"[{name}] ERROR: expected {key}={value}, got {body.get(key)}")
                    failed = True

            history_response = requests.get(f"{url}/history?limit=5", timeout=5)
            history_body = history_response.json()
            print(
                f"[{name}] GET /history -> {history_response.status_code} "
                f"(count={history_body.get('count')})"
            )
            history_response.raise_for_status()
            ids = [item.get("id") for item in history_body.get("history", [])]
            if record_id and record_id not in ids:
                print(f"[{name}] ERROR: saved record {record_id} not found in /history")
                failed = True
        except (requests.exceptions.RequestException, ValueError) as error:
            print(f"[{name}] Unable to verify {url}: {error}")
            failed = True

    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
