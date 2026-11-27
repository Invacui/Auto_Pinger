import logging

import requests

ENDPOINTS = [
    "https://api.myregulartrip.me/api/v1/health",
]


def ping_endpoints():
    for url in ENDPOINTS:
        try:
            response = requests.get(url, timeout=(10, 60))
            if response.ok:
                logging.info("Pinged %s. Status code: %s", url, response.status_code)
            else:
                logging.warning("Pinged %s. Status code: %s", url, response.status_code)
        except requests.RequestException as exc:
            logging.error("Error pinging %s: %s", url, exc)


def main():
    logging.basicConfig(level=logging.INFO)
    ping_endpoints()


if __name__ == "__main__":
    main()
