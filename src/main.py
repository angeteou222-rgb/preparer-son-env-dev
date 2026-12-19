"""Interroge le site de GitHub et affiche le code de réponse."""

import requests

print(requests.get("https://api.github.com", timeout=10).status_code)
