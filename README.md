# Skyscanner Scraper API

Scrape Skyscanner with a JSON API. This repo has working Python examples for DataGuru's Skyscanner scraper APIs: Skyscanner Car Service & Airport Transfers, Skyscanner Flight Details and Skyscanner Flight Search.

[DataGuru](https://dataguru.cc) runs the scraping, proxies, retries and parsing, and returns clean JSON. You pay only for successful requests, from $0.02 per request, out of a prepaid balance: no subscription. New accounts get $1.00 of free credit.

## Skyscanner APIs

| API | What it returns | Price | Page |
| --- | --- | --- | --- |
| [Skyscanner Car Service & Airport Transfers](#skyscanner-car-service-airport-transfers) | Scrape airport car hire, pick-and-drop transfer options, vehicle models, daily rental rates, and providers from Skyscanner. | $0.02 | [https://dataguru.cc/apis/skyscanner-car-service/](https://dataguru.cc/apis/skyscanner-car-service/) |
| [Skyscanner Flight Details](#skyscanner-flight-details) | Retrieve detailed flight itineraries, route duration, direct operating airlines, and airline contact details on Skyscanner. | $0.02 | [https://dataguru.cc/apis/skyscanner-flight-details/](https://dataguru.cc/apis/skyscanner-flight-details/) |
| [Skyscanner Flight Search](#skyscanner-flight-search) | Search flights between origin and destination on Skyscanner with prices, route statistics, airlines, and schedules. | $0.02 | [https://dataguru.cc/apis/skyscanner-flights-search/](https://dataguru.cc/apis/skyscanner-flights-search/) |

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
- Price: $0.02 per successful request ($20.00 per 1,000)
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
  "location": "string",
  "title": "string",
  "url": "https://example.com/...",
  "base_offer": {
    "name": "string",
    "lowest_price": 0.0,
    "currency": "USD"
  },
  "airport_service_facts": {
    "average_daily_price": "string",
    "most_popular_car": "string",
    "cheapest_price_found": "string",
    "cheapest_month_to_rent": "string",
    "most_popular_provider": "string",
    "best_time_to_book": "string"
  },
  "available_vehicles": [
    {
      "model": "string",
      "category": "string"
    }
  ],
  "airport_pickup_spots": [
    {
      "pickup_spot": "string",
      "price_per_day": "string",
      "url": "https://example.com/..."
    }
  ],
  "top_providers": [
    "string"
  ],
  "error": "string",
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
- Price: $0.02 per successful request ($20.00 per 1,000)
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
  "query": "string",
  "origin": "string",
  "destination": "string",
  "heading": "string",
  "url": "https://example.com/...",
  "route_stats": {
    "cheapest_flight_found": "string",
    "cheapest_month_to_fly": "string",
    "average_flight_time": "string",
    "most_popular_airline": "string",
    "average_flights_per_week": "string"
  },
  "direct_airlines": [
    "string"
  ],
  "total_matched": 0,
  "primary_flight": {
    "airline": "string",
    "price": "string",
    "departure_date": "2026-01-01T12:00:00Z",
    "stops": "string",
    "outbound": "string",
    "booking_url": "https://example.com/..."
  },
  "booking_contact": {
    "airline": "string",
    "official_website": "https://example.com/...",
    "booking_url": "https://example.com/...",
    "customer_support": "string"
  },
  "matched_flights": [
    {
      "airline": "string",
      "price": "string",
      "departure_date": "2026-01-01T12:00:00Z",
      "stops": "string",
      "outbound": "string",
      "booking_url": "https://example.com/..."
    }
  ],
  "error": "string",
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
- Price: $0.02 per successful request ($20.00 per 1,000)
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
  "origin": "string",
  "destination": "string",
  "heading": "string",
  "url": "https://example.com/...",
  "route_stats": {
    "cheapest_flight_found": "string",
    "cheapest_month_to_fly": "string",
    "average_flight_time": "string",
    "most_popular_airline": "string",
    "average_flights_per_week": "string"
  },
  "total_flights": 0,
  "flights": [
    {
      "airline": "string",
      "price": "string",
      "departure_date": "2026-01-01T12:00:00Z",
      "stops": "string",
      "outbound": "string",
      "booking_url": "https://example.com/..."
    }
  ],
  "alternative_airports": [
    {
      "airport": "string",
      "price": "string",
      "url": "https://example.com/..."
    }
  ],
  "error": "string",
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
- Other scraper APIs: [1688](https://github.com/dataguru-cc/1688-scraper-api), [Airbnb](https://github.com/dataguru-cc/airbnb-scraper-api), [Alibaba](https://github.com/dataguru-cc/alibaba-scraper-api), [AliExpress](https://github.com/dataguru-cc/aliexpress-scraper-api), [Amazon](https://github.com/dataguru-cc/amazon-scraper-api), [Apple App Store](https://github.com/dataguru-cc/apple-app-store-scraper-api), [arXiv](https://github.com/dataguru-cc/arxiv-scraper-api), [ASOS](https://github.com/dataguru-cc/asos-scraper-api), [Best Buy](https://github.com/dataguru-cc/best-buy-scraper-api), [Booking.com](https://github.com/dataguru-cc/booking-scraper-api), [Brave Search](https://github.com/dataguru-cc/brave-search-scraper-api), [CA State Bar](https://github.com/dataguru-cc/california-state-bar-scraper-api), [Capterra](https://github.com/dataguru-cc/capterra-scraper-api), [CoinGecko](https://github.com/dataguru-cc/coingecko-scraper-api), [CoinMarketCap](https://github.com/dataguru-cc/coinmarketcap-scraper-api), [Companies House](https://github.com/dataguru-cc/companies-house-scraper-api), [Costco](https://github.com/dataguru-cc/costco-scraper-api), [CourtListener](https://github.com/dataguru-cc/courtlistener-scraper-api), [Crunchbase](https://github.com/dataguru-cc/crunchbase-scraper-api), [Discord](https://github.com/dataguru-cc/discord-scraper-api), [DoorDash](https://github.com/dataguru-cc/doordash-scraper-api), [eBay](https://github.com/dataguru-cc/ebay-scraper-api), [Etsy](https://github.com/dataguru-cc/etsy-scraper-api), [Expedia](https://github.com/dataguru-cc/expedia-scraper-api), [Fiverr](https://github.com/dataguru-cc/fiverr-scraper-api), [FL Attorneys](https://github.com/dataguru-cc/florida-attorneys-scraper-api), [Flipkart](https://github.com/dataguru-cc/flipkart-scraper-api), [GitHub](https://github.com/dataguru-cc/github-scraper-api), [Glassdoor](https://github.com/dataguru-cc/glassdoor-scraper-api), [Google Flights](https://github.com/dataguru-cc/google-flights-scraper-api), [Google Patents](https://github.com/dataguru-cc/google-patents-scraper-api), [Google Play](https://github.com/dataguru-cc/google-play-scraper-api), [Google Scholar](https://github.com/dataguru-cc/google-scholar-scraper-api), [Google Search](https://github.com/dataguru-cc/google-search-scraper-api), [Grubhub](https://github.com/dataguru-cc/grubhub-scraper-api), [Home Depot](https://github.com/dataguru-cc/home-depot-scraper-api), [Hotels.com](https://github.com/dataguru-cc/hotels-com-scraper-api), [Instagram](https://github.com/dataguru-cc/instagram-scraper-api), [Investing.com](https://github.com/dataguru-cc/investing-com-scraper-api), [Justia](https://github.com/dataguru-cc/justia-scraper-api), [Kayak](https://github.com/dataguru-cc/kayak-scraper-api), [Kick](https://github.com/dataguru-cc/kick-scraper-api), [Lazada](https://github.com/dataguru-cc/lazada-scraper-api), [LinkedIn](https://github.com/dataguru-cc/linkedin-scraper-api), [MarketWatch](https://github.com/dataguru-cc/marketwatch-scraper-api), [Mercado Libre](https://github.com/dataguru-cc/mercado-libre-scraper-api), [Monster](https://github.com/dataguru-cc/monster-scraper-api), [NY Attorneys](https://github.com/dataguru-cc/new-york-attorneys-scraper-api), [OpenCorporates](https://github.com/dataguru-cc/opencorporates-scraper-api), [OpenTable](https://github.com/dataguru-cc/opentable-scraper-api), [PACER](https://github.com/dataguru-cc/pacer-scraper-api), [Pennsylvania Attorneys](https://github.com/dataguru-cc/pennsylvania-attorneys-scraper-api), [PitchBook](https://github.com/dataguru-cc/pitchbook-scraper-api), [Product Hunt](https://github.com/dataguru-cc/product-hunt-scraper-api), [PubMed](https://github.com/dataguru-cc/pubmed-scraper-api), [Reddit](https://github.com/dataguru-cc/reddit-scraper-api), [Redfin](https://github.com/dataguru-cc/redfin-scraper-api), [Resy](https://github.com/dataguru-cc/resy-scraper-api), [Rightmove](https://github.com/dataguru-cc/rightmove-scraper-api), [SEC EDGAR](https://github.com/dataguru-cc/sec-edgar-scraper-api), [Seeking Alpha](https://github.com/dataguru-cc/seeking-alpha-scraper-api), [Shopee](https://github.com/dataguru-cc/shopee-scraper-api), [Stack Overflow](https://github.com/dataguru-cc/stack-overflow-scraper-api), [Target](https://github.com/dataguru-cc/target-scraper-api), [TikTok](https://github.com/dataguru-cc/tiktok-scraper-api), [TradingView](https://github.com/dataguru-cc/tradingview-scraper-api), [TripAdvisor](https://github.com/dataguru-cc/tripadvisor-scraper-api), [Trulia](https://github.com/dataguru-cc/trulia-scraper-api), [TrustRadius](https://github.com/dataguru-cc/trustradius-scraper-api), [Twitch](https://github.com/dataguru-cc/twitch-scraper-api), [Uber Eats](https://github.com/dataguru-cc/uber-eats-scraper-api), [Upwork](https://github.com/dataguru-cc/upwork-scraper-api), [Vrbo](https://github.com/dataguru-cc/vrbo-scraper-api), [Walmart](https://github.com/dataguru-cc/walmart-scraper-api), [Wayfair](https://github.com/dataguru-cc/wayfair-scraper-api), [X (Twitter)](https://github.com/dataguru-cc/twitter-scraper-api), [Yahoo Finance](https://github.com/dataguru-cc/yahoo-finance-scraper-api), [YouTube](https://github.com/dataguru-cc/youtube-scraper-api), [Zillow](https://github.com/dataguru-cc/zillow-scraper-api), [ZoomInfo](https://github.com/dataguru-cc/zoominfo-scraper-api), [Zoopla](https://github.com/dataguru-cc/zoopla-scraper-api)

## License

The example code is MIT licensed. Use of the DataGuru API is subject to the [terms of service](https://dataguru.cc/terms/).
