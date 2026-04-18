# BDD Testing — D365 Commerce ESHOP APIs

Behavior-Driven Development (BDD) test suite for **Microsoft Dynamics 365 Commerce ESHOP APIs**, built with [Behave](https://behave.readthedocs.io/) (Python) and targeting an Azure API Management endpoint.

---

## Project Structure

```
BDD-Testing/
├── behave.ini                     # Behave runner configuration
├── requirements.txt               # Python dependencies
├── config/
│   └── env.json                   # API credentials and endpoint config
├── features/
│   ├── 01_general.feature         # Channel & organization API scenarios
│   ├── 02_products.feature        # Product search & details scenarios
│   ├── 03_carts.feature           # Cart management scenarios
│   ├── environment.py             # before_all / before_scenario hooks
│   └── steps/
│       ├── general_steps.py       # Step definitions for general APIs
│       ├── products_steps.py      # Step definitions for product APIs
│       └── carts_steps.py        # Step definitions for cart APIs
└── utils/
    └── api_client.py              # Shared HTTP client abstraction
```

---

## Prerequisites

- Python 3.8+
- Access to the D365 Commerce ESHOP Azure API Management endpoint
- Valid API credentials (JWT token + API key)

---

## Installation

```bash
pip install -r requirements.txt
```

---

## Configuration

Edit `config/env.json` with your environment credentials:

```json
{
  "base_url": "https://<your-apim-endpoint>/",
  "oun": "<operating-unit-number>",
  "x_access_token": "<jwt-bearer-token>",
  "x_api_key": "<api-key>",
  "channel_id": "<channel-id>",
  "content_type": "application/json",
  "tsfc_accept_language": "en-US"
}
```

> **Note:** Keep `env.json` out of version control in production. It contains sensitive credentials.

---

## Running Tests

Run the full test suite:

```bash
behave
```

Run a specific feature file:

```bash
behave features/01_general.feature
behave features/02_products.feature
behave features/03_carts.feature
```

Run a specific scenario by name:

```bash
behave --name "Get current channel information"
```

Run with verbose output:

```bash
behave --no-capture
```

---

## Test Scenarios

### Feature 1 — General Channel & Organization APIs (`01_general.feature`)

| Scenario | Description |
|---|---|
| Get current channel information | Calls `GetCurrentChannel`, asserts `OperatingUnitNumber` in response |
| Get active organization | Calls `GetActiveOrganization`, asserts `CustomerAccountNumber` in response |
| Activate organization | Calls `ActivateOrganization` with identity credentials, asserts successful activation |

### Feature 2 — Product APIs (`02_products.feature`)

| Scenario | Description |
|---|---|
| Search products (basic) | Full-text search by condition, asserts `ItemId` match |
| Search products (extended) | Extended search, asserts `RelatedProducts` field present |
| Get basic product details | Fetch by `RecordId`, asserts `ItemId` field |
| Get extended product details | Fetch by `RecordId`, asserts `ProductProperties` list |
| Search by criteria | AI-powered search with `@odata.count` validation |
| Search by product number | Direct lookup by `ProductNumber` |
| Get availability classification | Asserts `StockAvailabilityLabel` in availability results |
| Get scale pricing | Fetches tiered pricing for a product |
| Get units of measure | Asserts `Symbol` in UoM results |

### Feature 3 — Cart Management (`03_carts.feature`)

| Scenario | Description |
|---|---|
| Create a new cart | Creates cart with comment and requisition, asserts cart ID returned |
| Add cart lines | Creates cart then adds item `216-12`, asserts item appears in cart lines |

---

## How It Works

### API Client

All HTTP calls go through `utils/api_client.py`. The client sends **POST** requests to every endpoint (D365 Commerce API design). Headers are applied conditionally per call:

| Flag | Header Added |
|---|---|
| `use_api_key=True` | `x-api-key` |
| `use_channel_id=True` | `channelid` |
| `use_accept_language=True` | `TSFC-Accept-Language` |

### Test Lifecycle

- **`before_all`** — loads `config/env.json`, initialises a single `APIClient` shared across all tests via `context.client`
- **`before_scenario`** — resets `context.response` and `context.cart_id` to `None` before each scenario

### Context Object

| Key | Purpose |
|---|---|
| `context.client` | Shared `APIClient` instance |
| `context.response` | Last HTTP response — used by assertion steps |
| `context.cart_id` | Cart ID created in one step and reused in subsequent steps |

---

## Behave Configuration (`behave.ini`)

```ini
[behave]
paths = features
show_timings = true
show_skipped = false
color = true
```

---

## Dependencies

| Package | Version | Purpose |
|---|---|---|
| behave | 1.2.6 | BDD test runner |
| requests | 2.31.0 | HTTP client for API calls |
