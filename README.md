# Skyscanner Scraper API

Scrape Skyscanner with a JSON API. This repo has working Python examples for DataGuru's Skyscanner scraper APIs: Skyscanner Car Service & Airport Transfers, Skyscanner Flight Details and Skyscanner Flight Search.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.0014 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Skyscanner APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Skyscanner Car Service & Airport Transfers](#skyscanner-car-service-airport-transfers) | Scrape airport car hire, pick-and-drop transfer options, vehicle models, daily rental rates, and providers from Skyscanner. | $0.0014 | [https://dataguru.cc/apis/skyscanner-car-service/](https://dataguru.cc/apis/skyscanner-car-service/) |
| [Skyscanner Flight Details](#skyscanner-flight-details) | Retrieve detailed flight itineraries, route duration, direct operating airlines, and airline contact details on Skyscanner. | $0.0016 | [https://dataguru.cc/apis/skyscanner-flight-details/](https://dataguru.cc/apis/skyscanner-flight-details/) |
| [Skyscanner Flight Search](#skyscanner-flight-search) | Search flights between origin and destination on Skyscanner with prices, route statistics, airlines, and schedules. | $0.0014 | [https://dataguru.cc/apis/skyscanner-flights-search/](https://dataguru.cc/apis/skyscanner-flights-search/) |

## Quick start

1. Create a free account and an API key at [dashboard.dataguru.cc](https://dashboard.dataguru.cc).
2. Install and run:

```bash
git clone https://github.com/dataguru-cc/skyscanner-scraper-api.git
cd skyscanner-scraper-api
pip install -r requirements.txt
export DATAGURU_API_KEY="your key"
python examples/sdk_example.py skyscanner-car-service
```

## Examples

Every example covers all 3 Skyscanner APIs. Pass an API name to run just one; with no name each script runs them all, and each call is billed at the price above.

| File | Style | Run |
| --- | --- | --- |
| [`examples/sdk_example.py`](examples/sdk_example.py) | [DataGuru Python SDK](https://github.com/dataguru-cc/dataguru-python) (`pip install dataguru-sdk`), one function per API, saves JSON to `output/` | `python examples/sdk_example.py` |
| [`examples/requests_example.py`](examples/requests_example.py) | Plain `requests`, synchronous | `python examples/requests_example.py` |
| [`examples/async_example.py`](examples/async_example.py) | `asyncio` + `httpx`, concurrent with a limit | `python examples/async_example.py` |
| [`examples/scrapy_spider.py`](examples/scrapy_spider.py) | Scrapy spider, items to JSON/CSV | `scrapy runspider examples/scrapy_spider.py -O skyscanner.json` |

All requests use the header `Authorization: Api-Key YOUR_API_KEY`. Errors return `{"success": false, "error": {"code", "message", "request_id"}}`, with HTTP 402 when the balance runs out and 429 (with `Retry-After`) when rate limited. Failed requests are not charged.

## API reference

### Skyscanner Car Service & Airport Transfers

Scrape airport car hire, pick-and-drop transfer options, vehicle models, daily rental rates, and providers from Skyscanner.

- Endpoint: `POST https://api.dataguru.cc/api/v1/skyscanner/car-service`
- Price: $0.0014 per successful request ($1.40 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/skyscanner-car-service/
- Documentation: https://dataguru.cc/documentation/skyscanner-car-service/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `location` | string | yes | Airport IATA code or city name for airport pick-up/drop-off, e.g. JFK, LHR, Dubai |

**Response fields:** `location`, `title`, `url`, `base_offer`, `airport_service_facts`, `available_vehicles`, `airport_pickup_spots`, `top_providers`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/skyscanner/car-service" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"location": "JFK"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "location": "JFK",
  "title": "New York John F. Kennedy Airport car hire",
  "url": "https://www.skyscanner.net/car-hire-from/jfk/",
  "base_offer": {
    "name": "New York John F. Kennedy Airport car hire",
    "lowest_price": 21,
    "currency": "GBP"
  },
  "airport_service_facts": {
    "average_daily_price": "£158",
    "most_popular_car": "Medium",
    "cheapest_price_found": "£21",
    "cheapest_month_to_rent": "February",
    "providers_at_new_york_john_f._kennedy_airport": "20",
    "most_popular_provider": "Budget",
    "best_time_to_book": "3 weeks before"
  },
  "available_vehicles": [
    {
      "model": "Volkswagen Taos",
      "category": "compact SUV"
    },
    {
      "model": "Toyota Corolla",
      "category": "intermediate"
    },
    {
      "model": "Mitsubishi Mirage",
      "category": "economy"
    }
  ],
  "airport_pickup_spots": [
    {
      "pickup_spot": "New York Newark Airport26",
      "price_per_day": "£35",
      "url": "https://www.skyscanner.net/car-hire-from/ewr/car-hire-from-new-york-newark-airport.html"
    },
    {
      "pickup_spot": "New York LaGuardia Airport26",
      "price_per_day": "£40",
      "url": "https://www.skyscanner.net/car-hire-from/lga/car-hire-from-new-york-laguardia-airport.html"
    }
  ],
  "top_providers": [
    "Budget",
    "Enterprise",
    "Hertz",
    "Avis",
    "Sixt"
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Skyscanner Car Service & Airport Transfers",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Skyscanner Flight Details

Retrieve detailed flight itineraries, route duration, direct operating airlines, and airline contact details on Skyscanner.

- Endpoint: `POST https://api.dataguru.cc/api/v1/skyscanner/flights/details`
- Price: $0.0016 per successful request ($1.60 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/skyscanner-flight-details/
- Documentation: https://dataguru.cc/documentation/skyscanner-flight-details/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `airline_query` | string | no | Airline name or flight query, e.g. Emirates, British Airways Default: `Emirates`. |
| `destination` | string | yes | Destination airport IATA code or city name, e.g. LHR, JFK |
| `origin` | string | yes | Departure airport IATA code or city name, e.g. DXB, LHR |

**Response fields:** `query`, `origin`, `destination`, `heading`, `url`, `route_stats`, `direct_airlines`, `total_matched`, `primary_flight`, `booking_contact`, `matched_flights`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/skyscanner/flights/details" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"destination": "LHR", "origin": "DXB"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "query": "DXB",
  "origin": "DXB",
  "destination": "LHR",
  "heading": "Cheap Flights from Dubai (DXB) to London Heathrow (LHR)",
  "url": "https://www.skyscanner.net/routes/dxb/lhr/",
  "route_stats": {
    "cheapest_flight_found": "£147",
    "cheapest_month_to_fly": "February",
    "average_flight_time": "8 hrs",
    "most_popular_airline": "Emirates",
    "average_flights_per_week": "224"
  },
  "direct_airlines": [
    "Emirates",
    "British Airways",
    "Virgin Atlantic",
    "Ryanair",
    "easyJet"
  ],
  "total_deals_scraped": 16,
  "primary_flight": {
    "airline": "Royal Air Maroc",
    "price": "£147",
    "departure_date": "Tue, 16 Feb",
    "stops": "1 stop",
    "outbound": "indirect flight with Royal Air Maroc, departs from Dubai on Tue, 16 Feb, arriving in London Heathrow",
    "booking_url": "https://www.skyscanner.net/transport/flights/DXB/LHR/20270216?locale=en-GB&market=UK&currency=GBP&priceSourceId=taps-taps&priceTrace=%7Bbl%7D%3A202612131854%2AI%2ADXB%2ALHR%2A20270216%2Actuk%2AAT&pq_prevCurrency=GBP&pq_prevPrice=147"
  },
  "airline_matched": true,
  "booking_contact": {
    "airline": "Royal Air Maroc",
    "official_website": "https://www.google.com/search?q=Royal+Air+Maroc+official+website",
    "booking_url": "https://www.google.com/search?q=Book+Royal+Air+Maroc+flight+ticket",
    "customer_support": "Check official website"
  },
  "flights": [
    {
      "airline": "Royal Air Maroc",
      "price": "£147",
      "departure_date": "Tue, 16 Feb",
      "stops": "1 stop",
      "outbound": "indirect flight with Royal Air Maroc, departs from Dubai on Tue, 16 Feb, arriving in London Heathrow",
      "booking_url": "https://www.skyscanner.net/transport/flights/DXB/LHR/20270216?locale=en-GB&market=UK&currency=GBP&priceSourceId=taps-taps&priceTrace=%7Bbl%7D%3A202612131854%2AI%2ADXB%2ALHR%2A20270216%2Actuk%2AAT&pq_prevCurrency=GBP&pq_prevPrice=147"
    },
    {
      "airline": "Royal Air Maroc",
      "price": "£148",
      "departure_date": "Fri, 23 Apr",
      "stops": "1 stop",
      "outbound": "indirect flight with Royal Air Maroc, departs from Dubai on Fri, 23 Apr, arriving in London Heathrow",
      "booking_url": "https://www.skyscanner.net/transport/flights/DXB/LHR/20270423?locale=en-GB&market=UK&currency=GBP&priceSourceId=taps-taps&priceTrace=%7Bbl%7D%3A202612082136%2AI%2ADXB%2ALHR%2A20270423%2Actuk%2AAT&pq_prevCurrency=GBP&pq_prevPrice=148"
    },
    {
      "airline": "Royal Air Maroc",
      "price": "£148",
      "departure_date": "Tue, 12 Oct",
      "stops": "1 stop",
      "outbound": "indirect flight with Royal Air Maroc, departs from Dubai on Tue, 12 Oct, arriving in London Heathrow",
      "booking_url": "https://www.skyscanner.net/transport/flights/DXB/LHR/20271012?locale=en-GB&market=UK&currency=GBP&priceSourceId=taps-taps&priceTrace=%7Bbl%7D%3A202612131640%2AI%2ADXB%2ALHR%2A20271012%2Aoojo%2AAT&pq_prevCurrency=GBP&pq_prevPrice=148"
    }
  ],
  "alternative_airports": [
    {
      "airport": "London City",
      "price": "£200",
      "url": "https://www.skyscanner.net/transport/flights/DXB/LCY/20270202?locale=en-GB&market=UK&currency=GBP&priceSourceId=taps-taps&priceTrace=%7Bbl%7D%3A202612122131%2AI%2ADXB%2ALCY%2A20270202%2Amtuk%2AVF&pq_prevCurrency=GBP&pq_prevPrice=200"
    },
    {
      "airport": "London Heathrow",
      "price": "£147",
      "url": "https://www.skyscanner.net/transport/flights/DXB/LHR/20270216?locale=en-GB&market=UK&currency=GBP&priceSourceId=taps-taps&priceTrace=%7Bbl%7D%3A202612131854%2AI%2ADXB%2ALHR%2A20270216%2Actuk%2AAT&pq_prevCurrency=GBP&pq_prevPrice=147"
    },
    {
      "airport": "London Gatwick",
      "price": "£119",
      "url": "https://www.skyscanner.net/transport/flights/DXB/LGW/20271020?locale=en-GB&market=UK&currency=GBP&priceSourceId=taps-taps&priceTrace=%7Bbl%7D%3A202612131640%2AI%2ADXB%2ALGW%2A20271020%2Awauk%2AXQ&pq_prevCurrency=GBP&pq_prevPrice=119"
    }
  ],
  "travel_faqs": [
    "How much are return flights from Dubai to London Heathrow?",
    "How long does it take to fly from Dubai to London Heathrow?",
    "Which airlines fly direct from Dubai to London Heathrow?",
    "How many flights are there a week from Dubai to London Heathrow?",
    "When is the cheapest time to fly from Dubai to London Heathrow?"
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Skyscanner Flight Details",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

### Skyscanner Flight Search

Search flights between origin and destination on Skyscanner with prices, route statistics, airlines, and schedules.

- Endpoint: `POST https://api.dataguru.cc/api/v1/skyscanner/flights/search`
- Price: $0.0014 per successful request ($1.40 per 1,000)
- Rate limit: 60 requests/minute
- Page and live playground: https://dataguru.cc/apis/skyscanner-flights-search/
- Documentation: https://dataguru.cc/documentation/skyscanner-flights-search/

| Parameter | Type | Required | Description |
| --- | --- | --- | --- |
| `destination` | string | yes | Destination airport IATA code or city name, e.g. JFK, LHR, Dubai |
| `origin` | string | yes | Departure airport IATA code or city name, e.g. DXB, LHR, London |

**Response fields:** `origin`, `destination`, `heading`, `url`, `route_stats`, `total_flights`, `flights`, `alternative_airports`, `error`, plus `_metadata`

```bash
curl -X POST "https://api.dataguru.cc/api/v1/skyscanner/flights/search" \
  -H "Authorization: Api-Key $DATAGURU_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"destination": "JFK", "origin": "DXB"}'
```

<details><summary>Response schema</summary>

Values are type placeholders from the API's published schema, not real data.

```json
{
  "origin": "DXB",
  "destination": "JFK",
  "heading": "Cheap Flights from Dubai (DXB) to New York John F. Kennedy (JFK)",
  "url": "https://www.skyscanner.net/routes/dxb/jfk/",
  "route_stats": {
    "cheapest_flight_found": "£316",
    "cheapest_month_to_fly": "January",
    "average_flight_time": "14 hrs, 21 mins",
    "most_popular_airline": "Emirates",
    "average_flights_per_week": "18"
  },
  "operating_airlines": [
    "Emirates",
    "Ryanair",
    "easyJet",
    "British Airways",
    "Jet2"
  ],
  "total_flights": 16,
  "flights": [
    {
      "airline": "Jazeera Airways",
      "price": "£316",
      "departure_date": "Wed, 20 Jan",
      "stops": "1 stop",
      "outbound": "indirect flight with Jazeera Airways, departs from Dubai on Wed, 20 Jan, arriving in New York John F. Kennedy",
      "booking_url": "https://www.skyscanner.net/transport/flights/DXB/JFK/20270120?locale=en-GB&market=UK&currency=GBP&priceSourceId=taps-taps&priceTrace=%7Bbl%7D%3A202612072243%2AI%2ADXB%2AJFK%2A20270120%2Aeduk%2AJ9&pq_prevCurrency=GBP&pq_prevPrice=316"
    },
    {
      "airline": "Kuwait Airways",
      "price": "£348",
      "departure_date": "Fri, 24 Sep",
      "stops": "1 stop",
      "outbound": "indirect flight with Kuwait Airways, departs from Dubai on Fri, 24 Sep, arriving in New York John F. Kennedy",
      "booking_url": "https://www.skyscanner.net/transport/flights/DXB/JFK/20270924?locale=en-GB&market=UK&currency=GBP&priceSourceId=taps-taps&priceTrace=%7Bbl%7D%3A202612151055%2AI%2ADXB%2AJFK%2A20270924%2Akuwa%2AKU&pq_prevCurrency=GBP&pq_prevPrice=348"
    },
    {
      "airline": "Kuwait Airways",
      "price": "£348",
      "departure_date": "Tue, 15 Jun",
      "stops": "1 stop",
      "outbound": "indirect flight with Kuwait Airways, departs from Dubai on Tue, 15 Jun, arriving in New York John F. Kennedy",
      "booking_url": "https://www.skyscanner.net/transport/flights/DXB/JFK/20270615?locale=en-GB&market=UK&currency=GBP&priceSourceId=taps-taps&priceTrace=%7Bbl%7D%3A202612151054%2AI%2ADXB%2AJFK%2A20270615%2Akuwa%2AKU&pq_prevCurrency=GBP&pq_prevPrice=348"
    }
  ],
  "alternative_airports": [
    {
      "airport": "New York LaGuardia",
      "price": "£467",
      "url": "https://www.skyscanner.net/transport/flights/DXB/LGA/20270215?locale=en-GB&market=UK&currency=GBP&priceSourceId=taps-taps&priceTrace=%7Bbl%7D%3A202612091738%2AI%2ADXB%2ALGA%2A20270215%2Askyp%2ARJ&pq_prevCurrency=GBP&pq_prevPrice=467"
    },
    {
      "airport": "New York Newark",
      "price": "£321",
      "url": "https://www.skyscanner.net/transport/flights/DXB/EWR/20270118?locale=en-GB&market=UK&currency=GBP&priceSourceId=taps-taps&priceTrace=%7Bbl%7D%3A202612141826%2AI%2ADXB%2AEWR%2A20270118%2Aeduk%2AJ9&pq_prevCurrency=GBP&pq_prevPrice=321"
    },
    {
      "airport": "New York John F. Kennedy",
      "price": "£316",
      "url": "https://www.skyscanner.net/transport/flights/DXB/JFK/20270120?locale=en-GB&market=UK&currency=GBP&priceSourceId=taps-taps&priceTrace=%7Bbl%7D%3A202612072243%2AI%2ADXB%2AJFK%2A20270120%2Aeduk%2AJ9&pq_prevCurrency=GBP&pq_prevPrice=316"
    }
  ],
  "travel_faqs": [
    "How much are return flights from Dubai to New York John F. Kennedy?",
    "How long does it take to fly from Dubai to New York John F. Kennedy?",
    "Which airlines fly direct from Dubai to New York John F. Kennedy?",
    "How many flights are there a week from Dubai to New York John F. Kennedy?",
    "When is the cheapest time to fly from Dubai to New York John F. Kennedy?"
  ],
  "_metadata": {
    "request_id": "3f6c1a2e-8b4d-4c1e-9a7f-2d5e6b7c8d9e",
    "execution_time_ms": 842,
    "endpoint": "Skyscanner Flight Search",
    "mode": "live",
    "format": "json",
    "timestamp": "2026-01-01T12:00:00+00:00"
  }
}
```

</details>

## More

- Python SDK and examples for all DataGuru APIs: [github.com/dataguru-cc/dataguru-python](https://github.com/dataguru-cc/dataguru-python) ([docs](https://dataguru-python.readthedocs.io/))
- Every API, with a live playground: [https://dataguru.cc/apis/](https://dataguru.cc/apis/)
- Use DataGuru from Claude, ChatGPT or Cursor through the MCP server: [https://dataguru.cc/mcp/](https://dataguru.cc/mcp/)
- Run thousands of inputs from a CSV at half price with batch jobs: [https://dataguru.cc/documentation/](https://dataguru.cc/documentation/)
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [SHEIN](https://github.com/dataguru-cc/shein-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [State Bar of Texas](https://github.com/dataguru-cc/state-bar-of-texas-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [USPTO](https://github.com/dataguru-cc/uspto-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [WIPO](https://github.com/dataguru-cc/wipo-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [Yelp](https://github.com/dataguru-cc/yelp-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
