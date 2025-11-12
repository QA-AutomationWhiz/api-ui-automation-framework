import requests
import logging
from typing import Dict, Any

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class APIClient:
    def __init__(self, base_url: str):
        self.base_url = base_url
        self.session = requests.Session()

    def post(self, endpoint: str, data: Dict[str, Any], headers=None) -> requests.Response:
        url = f"{self.base_url}/{endpoint}"
        logger.info(f"POST {url} with data: {data}")
        response = self.session.post(url, json=data, headers=headers)
        logger.info(f"Response {response.status_code}: {response.json()}")
        return response

    def get(self, endpoint: str, params=None) -> requests.Response:
        url = f"{self.base_url}/{endpoint}"
        response = self.session.get(url, params=params)
        return response