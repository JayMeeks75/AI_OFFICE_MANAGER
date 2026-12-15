import re
import time
import requests
from urllib.parse import urljoin


def clean_text(text: str) -> str:

    text = re.sub(r"\s+", " ", text)

    return text.strip()


def normalize_url(base: str, link: str) -> str:

    return urljoin(base, link)


def safe_request(url, retries=3, timeout=15):

    for attempt in range(retries):

        try:

            r = requests.get(url, timeout=timeout)

            if r.status_code == 200:
                return r

        except Exception:
            pass

        time.sleep(2)

    return None


def save_file(path, data):

    with open(path, "w", encoding="utf-8") as f:
        f.write(data)


def append_file(path, data):

    with open(path, "a", encoding="utf-8") as f:
        f.write(data + "\n")