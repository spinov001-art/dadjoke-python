"""Python client for icanhazdadjoke API."""

import requests

BASE = "https://icanhazdadjoke.com"
HEADERS = {"Accept": "application/json", "User-Agent": "dadjoke-python (https://github.com/spinov001-art/dadjoke-python)"}


class DadJokeClient:
    def __init__(self, timeout=10):
        self.timeout = timeout

    def random(self):
        r = requests.get(BASE, headers=HEADERS, timeout=self.timeout)
        r.raise_for_status()
        return r.json()["joke"]

    def get(self, joke_id):
        r = requests.get(f"{BASE}/j/{joke_id}", headers=HEADERS, timeout=self.timeout)
        r.raise_for_status()
        return r.json()["joke"]

    def search(self, term, page=1, limit=20):
        params = {"term": term, "page": page, "limit": limit}
        r = requests.get(f"{BASE}/search", headers=HEADERS, params=params, timeout=self.timeout)
        r.raise_for_status()
        data = r.json()
        return [j["joke"] for j in data["results"]]


if __name__ == "__main__":
    client = DadJokeClient()
    print("Random joke:", client.random())
    print("\nCat jokes:")
    for j in client.search("cat")[:3]:
        print(f"  - {j}")
