import os

import requests


def test_dashboard_is_ready():
    assert requests.get(f"{os.environ['DASHBOARD_URL']}/_stcore/health", timeout=10).status_code == 200
