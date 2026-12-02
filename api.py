import os
import time
from urllib.parse import quote

import requests

BASE_URL = "https://api.clashroyale.com/v1"


def get_data(endpoint):
    api_key = os.environ.get("CLASH_API_KEY", "").strip()
    if not api_key:
        raise RuntimeError("Define CLASH_API_KEY en la terminal antes de ejecutar el programa.")

    headers = {"Authorization": f"Bearer {api_key}"}
    for attempt in range(3):
        response = requests.get(BASE_URL + endpoint, headers=headers, timeout=30)
        if response.status_code in (500, 502, 503, 504) and attempt < 2:
            delay = 5 * (2 ** attempt)
            print(f"API error {response.status_code}. Retrying in {delay} seconds...")
            time.sleep(delay)
            continue
        response.raise_for_status()
        return response.json()


def get_player(tag):
    return get_data(f"/players/{quote(tag, safe='')}")


def get_clan(tag):
    return get_data(f"/clans/{quote(tag, safe='')}")


def get_battlelog(tag):
    return get_data(f"/players/{quote(tag, safe='')}/battlelog")
