import yaml
import requests


def load_yaml(raw_text: str):
    # unsafe loader
    return yaml.load(raw_text, Loader=yaml.Loader)


def fetch_remote(url: str):
    # SSRF style issue
    resp = requests.get(url, timeout=3)
    return {
        "status_code": resp.status_code,
        "headers": dict(resp.headers),
        "text": resp.text[:500],
    }
