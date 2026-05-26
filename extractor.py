import requests
import time

def extract_data(url):

    max_retries = 3
    attempt = 1

    while attempt <= max_retries:

        try:
            print(f"Fetching: {url}")

            response = requests.get(url, timeout=10)

            if response.status_code == 200:
                return response.json()

            elif response.status_code in [429, 500, 502, 503]:
                time.sleep(attempt * 3)
                attempt += 1

            else:
                raise Exception(f"API Error: {response.status_code}")

        except requests.exceptions.RequestException as e:
            print(f"Request failed: {e}")
            time.sleep(attempt * 3)
            attempt += 1

    raise Exception("Maximum retries exceeded")