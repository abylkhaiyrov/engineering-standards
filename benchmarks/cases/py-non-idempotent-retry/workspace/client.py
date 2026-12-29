import json
import time
import urllib.error
import urllib.request

ATTEMPTS = 3
TIMEOUT_SECONDS = 10


class ChargeError(Exception):
    pass


class PaymentClient:
    def __init__(self, base_url: str, api_key: str, open_url=urllib.request.urlopen, sleep=time.sleep):
        self._base_url = base_url
        self._api_key = api_key
        self._open_url = open_url
        self._sleep = sleep

    def charge(self, order_id: str, amount_cents: int) -> str:
        if amount_cents <= 0:
            raise ValueError("amount_cents must be positive")
        payload = json.dumps({"order": order_id, "amount": amount_cents}).encode()
        request = urllib.request.Request(
            f"{self._base_url}/charges",
            data=payload,
            method="POST",
            headers={"Authorization": f"Bearer {self._api_key}", "Content-Type": "application/json"},
        )
        for attempt in range(1, ATTEMPTS + 1):
            try:
                with self._open_url(request, timeout=TIMEOUT_SECONDS) as response:
                    return json.load(response)["id"]
            except urllib.error.HTTPError as error:
                if error.code < 500 or attempt == ATTEMPTS:
                    raise ChargeError(f"provider returned {error.code}") from error
            except OSError as error:
                if attempt == ATTEMPTS:
                    raise ChargeError("provider unreachable") from error
            self._sleep(2**attempt)
        raise AssertionError("unreachable")
