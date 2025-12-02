---
name: geocoding
description: Geocode city and location information using the YAT Geo DB API. Use when you need to search for cities, get geographic coordinates, find locations within a radius, or retrieve detailed geographic metadata for US, Canada, and Mexico locations.
license: MIT
---

# Geocoding Skill

This skill enables geocoding and geographic lookup using the YAT Geo DB API, which provides comprehensive coverage for the United States, Canada, and Mexico.

## API Base URL

The YAT Geo DB API must be deployed by the user. The default base URL is:
```
http://localhost:8000
```

Ask the user for their API base URL if they have deployed it to a different location.

## Available Endpoints

### 1. Fuzzy Search (`/api/search/`)

Search for cities, zip codes, and geographic locations using autocomplete-style fuzzy matching.

**Method:** GET

**Parameters:**
| Parameter | Required | Description |
|-----------|----------|-------------|
| `q` | Yes | Query string to search (e.g., "New York", "90210") |
| `num_results` | No | Number of results to return (default: 8) |
| `include_ref` | No | Include reference data (city, state, zip, country) |
| `geo_type` | No | Filter by geography type (e.g., "City", "ZipCode") |
| `ref_data.country` | No | Filter by country code (e.g., "US", "CA", "MX") |
| `ref_data.state_prov` | No | Filter by state/province code (e.g., "CA", "NY", "ON") |
| `is_zip_code` | No | Filter to only zip codes |
| `is_aggregate` | No | Filter aggregate regions |

**Example Request:**
```
GET /api/search/?q=San+Francisco&num_results=5&include_ref=true
```

**Example Response:**
```json
{
  "results": [
    {
      "display_name": "San Francisco, CA",
      "latitude": 37.7749,
      "longitude": -122.4194,
      "geo_type": "City",
      "ref_data": {
        "country": "US",
        "state_prov": "CA",
        "city": "San Francisco"
      },
      "population": 873965,
      "timezone": "America/Los_Angeles",
      "shape_id": 12345,
      "shape_ref_code": "US__CA__San_Francisco"
    }
  ]
}
```

### 2. Fetch Shape Details (`/api/fetch/`)

Retrieve detailed geographic information for a specific location by its ID or reference code.

**Method:** GET

**Parameters:**
| Parameter | Required | Description |
|-----------|----------|-------------|
| `shape_id` | One required | Numeric identifier for the shape |
| `shape_ref_code` | One required | Reference code (format: `country__state__name`) |

**Example Request:**
```
GET /api/fetch/?shape_ref_code=US__CA__San_Francisco
```

**Response includes:**
- Display name and coordinates (latitude/longitude)
- Bounding box coordinates
- Classification type (City, ZipCode, etc.)
- Reference data (country, state/province, zip code)
- Population statistics
- Timezone information
- Related shape identifiers

### 3. Radius Search (`/api/radius/`)

Find all locations within a specified radius of a center point.

**Method:** GET

**Parameters:**
| Parameter | Required | Description |
|-----------|----------|-------------|
| `shape_id` | One required | Numeric ID of center point |
| `shape_ref_code` | One required | Reference code of center point |
| `radius` | No | Search radius in kilometers (default: 50, min: 1) |
| `country_exact` | No | Limit results to same country (boolean) |

**Example Request:**
```
GET /api/radius/?shape_ref_code=US__CA__San_Francisco&radius=25&country_exact=true
```

## Usage Instructions

### To search for a city:

Use WebFetch to query the search endpoint:

```
WebFetch: {base_url}/api/search/?q={city_name}&num_results=10&include_ref=true
```

### To get coordinates for a specific location:

1. First search for the location to get its `shape_ref_code`
2. Then fetch the full details:

```
WebFetch: {base_url}/api/fetch/?shape_ref_code={ref_code}
```

### To find nearby cities:

1. Get the shape_ref_code of the center location
2. Query the radius endpoint:

```
WebFetch: {base_url}/api/radius/?shape_ref_code={ref_code}&radius={km}
```

## Reference Code Format

Reference codes follow the hierarchical format:
```
{country}__{state_prov}__{name}
```

Examples:
- `US__CA__Los_Angeles` - Los Angeles, California, USA
- `US__NY__New_York` - New York City, New York, USA
- `CA__ON__Toronto` - Toronto, Ontario, Canada
- `MX__DF__Mexico_City` - Mexico City, Mexico

## Data Coverage

The YAT Geo DB provides geographic data for:
- **United States**: All 50 states, territories, cities, and zip codes
- **Canada**: All provinces and territories, cities, and postal codes
- **Mexico**: All states and major cities

## Setting Up the API

If the user needs to deploy the API:

1. Clone the repository:
   ```bash
   git clone https://github.com/yat-co/yat_geo_db_api.git
   cd yat_geo_db_api
   ```

2. Build and run with Docker:
   ```bash
   docker-compose -f docker-compose.yaml build --no-cache
   docker-compose -f docker-compose.yaml up
   ```

3. The API will be available at `http://localhost:8000`

## Python Library Alternative

For direct Python integration without the API, users can install the `yat-geo-db` package:

```bash
pip install yat-geo-db
```

```python
from yat_geo_db import load_data, fuzzy_search, get_shape_by_ref_code, radius_search

# Load the geographic data (downloads and caches locally)
load_data()

# Fuzzy search for locations
results = fuzzy_search("San Francisco", num_results=5, country="US")

# Get details by reference code
shape = get_shape_by_ref_code("US__CA__San_Francisco")

# Find locations within 50 miles
nearby = radius_search("US__CA__San_Francisco", radius_miles=50)
```

## Common Tasks

### Get coordinates for a city
1. Search for the city name
2. Extract `latitude` and `longitude` from results

### Find the timezone for a location
1. Search or fetch the location
2. Extract the `timezone` field (IANA timezone format)

### Get population data
1. Fetch the location details
2. Extract the `population` field

### Find cities near a specific location
1. Get the reference code for the center location
2. Use radius search with desired distance
3. Filter results by `geo_type: "City"` if needed
