"""Skyscanner scraper API: DataGuru Python SDK example.

Runs DataGuru's Skyscanner APIs and prints the JSON they return:
  - Skyscanner Car Service & Airport Transfers: $0.0014 per successful request ($1.40 per 1,000)
  - Skyscanner Flight Details: $0.0016 per successful request ($1.60 per 1,000)
  - Skyscanner Flight Search: $0.0014 per successful request ($1.40 per 1,000)

Setup:
    pip install -r requirements.txt
    export DATAGURU_API_KEY="your key"   # free credit at https://dashboard.dataguru.cc

Run:
    python examples/sdk_example.py            # every API below
    python examples/sdk_example.py skyscanner-car-service
"""
import json
import sys
from pathlib import Path

from dataguru import DataGuru, DataGuruError

def skyscanner_car_service(dg):
    """Skyscanner Car Service & Airport Transfers: Scrape airport car hire, pick-and-drop transfer options, vehicle models, daily rental rates, and providers from Skyscanner."""
    return dg.call(
        "skyscanner-car-service",
        location="JFK",
    )


def skyscanner_flight_details(dg):
    """Skyscanner Flight Details: Retrieve detailed flight itineraries, route duration, direct operating airlines, and airline contact details on Skyscanner."""
    return dg.call(
        "skyscanner-flight-details",
        destination="LHR",
        origin="DXB",
    )


def skyscanner_flights_search(dg):
    """Skyscanner Flight Search: Search flights between origin and destination on Skyscanner with prices, route statistics, airlines, and schedules."""
    return dg.call(
        "skyscanner-flights-search",
        destination="JFK",
        origin="DXB",
    )


EXAMPLES = {
    "skyscanner-car-service": skyscanner_car_service,
    "skyscanner-flight-details": skyscanner_flight_details,
    "skyscanner-flights-search": skyscanner_flights_search,
}
DEFAULT = ['skyscanner-car-service', 'skyscanner-flight-details', 'skyscanner-flights-search']


def main(names):
    out = Path("output")
    out.mkdir(exist_ok=True)
    with DataGuru() as dg:  # reads DATAGURU_API_KEY
        for name in names:
            data = EXAMPLES[name](dg)
            (out / f"{name}.json").write_text(json.dumps(data, indent=2, ensure_ascii=False))
            print(f"{name}: saved output/{name}.json")
            print(json.dumps(data, indent=2, ensure_ascii=False)[:1500])


if __name__ == "__main__":
    names = sys.argv[1:] or DEFAULT
    unknown = [n for n in names if n not in EXAMPLES]
    if unknown:
        sys.exit(f"Unknown API {unknown}. Choose from: {', '.join(EXAMPLES)}")
    try:
        main(names)
    except DataGuruError as error:
        sys.exit(f"DataGuru error: {error}")
