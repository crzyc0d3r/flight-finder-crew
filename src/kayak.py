"""Build Kayak flight-search URLs from structured trip parameters."""

BASE_URL = "https://www.kayak.com/flights"


def kayak_url(departure: str, destination: str, date: str, return_date: str | None = None) -> str:
    """Return a Kayak search URL.

    departure / destination: 3-letter airport codes (e.g. SFO, JFK).
    date / return_date: ISO dates (YYYY-MM-DD).
    """
    url = f"{BASE_URL}/{departure.upper()}-{destination.upper()}/{date}"
    if return_date:
        url += f"/{return_date}"
    return f"{url}?currency=USD"
