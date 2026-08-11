import httpx

class Client:
    def __init__(self, base_url: str, api_key: str | None = None):
        self._base_url = base_url.rstrip("/")
        headers = {"Content-Type": "application/json"}
        if api_key:
            headers["Authorization"] = f"Bearer {api_key}"
        self._client = httpx.Client(base_url=self._base_url, headers=headers)

    def _request(self, method: str, path: str, body: dict | None = None):
        resp = self._client.request(method, path, json=body)
        resp.raise_for_status()
        return resp.json()
