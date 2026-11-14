"""
XBOM Sample — HTTP API Client.

Demonstrates usage of the requests library for HTTP operations.
"""

from typing import Any, Optional

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry


class APIClient:
    """A simple HTTP client wrapping the requests library."""

    DEFAULT_TIMEOUT = 30
    DEFAULT_RETRIES = 3

    def __init__(
        self,
        base_url: str,
        timeout: int = DEFAULT_TIMEOUT,
        retries: int = DEFAULT_RETRIES,
    ) -> None:
        self.base_url = base_url.rstrip("/")
        self.timeout = timeout

        # Configure retry strategy
        retry_strategy = Retry(
            total=retries,
            backoff_factor=1,
            status_forcelist=[429, 500, 502, 503, 504],
        )
        adapter = HTTPAdapter(max_retries=retry_strategy)

        self.session = requests.Session()
        self.session.mount("https://", adapter)
        self.session.mount("http://", adapter)
        self.session.headers.update(
            {
                "User-Agent": "xbom-sample/1.0",
                "Accept": "application/json",
            }
        )

    def get(self, path: str, params: Optional[dict] = None) -> Any:
        """Send a GET request."""
        url = f"{self.base_url}/{path.lstrip('/')}"
        response = self.session.get(url, params=params, timeout=self.timeout)
        response.raise_for_status()
        return response.json()

    def post(self, path: str, data: Any) -> Any:
        """Send a POST request with JSON body."""
        url = f"{self.base_url}/{path.lstrip('/')}"
        response = self.session.post(url, json=data, timeout=self.timeout)
        response.raise_for_status()
        return response.json()

    def download(self, path: str, dest: str) -> int:
        """Download a file from the API, returning bytes written."""
        url = f"{self.base_url}/{path.lstrip('/')}"
        response = self.session.get(url, stream=True, timeout=self.timeout)
        response.raise_for_status()

        bytes_written = 0
        with open(dest, "wb") as f:
            for chunk in response.iter_content(chunk_size=8192):
                f.write(chunk)
                bytes_written += len(chunk)

        return bytes_written

    def close(self) -> None:
        """Close the underlying session."""
        self.session.close()
