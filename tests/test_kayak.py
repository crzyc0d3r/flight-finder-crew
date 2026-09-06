import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.kayak import kayak_url


def test_one_way():
    assert kayak_url("sfo", "jfk", "2026-09-21") == \
        "https://www.kayak.com/flights/SFO-JFK/2026-09-21?currency=USD"


def test_round_trip():
    assert kayak_url("SFO", "JFK", "2026-09-21", "2026-09-28") == \
        "https://www.kayak.com/flights/SFO-JFK/2026-09-21/2026-09-28?currency=USD"


if __name__ == "__main__":
    test_one_way()
    test_round_trip()
    print("kayak tests passed")
