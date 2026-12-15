# crawlora-grailed — Grailed API client for Python

Python client for Crawlora's hosted Grailed API. It exposes 11 API endpoints covering active and sold fashion listings, designers, seller details, and categories. Requests go to [Crawlora](https://crawlora.net/?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=grailed-python-homepage); the package does not run a browser or scrape
Grailed locally. A Crawlora account and `CRAWLORA_API_KEY` are required,
and API use is billed under your Crawlora account. Crawlora is independent from and not endorsed by
Grailed or its owners.

[Try in Playground](https://crawlora.net/playground?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=grailed-python-playground) · [Sign up](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=grailed-python-signup) · [Get an API key](https://crawlora.net/app/api-keys?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=grailed-python-api-keys) · [Pricing](https://crawlora.net/pricing?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=grailed-python-pricing)

## Install

```sh
python -m pip install crawlora-grailed
```

## Get an API key

Create an account at [crawlora.net](https://crawlora.net/signup?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=grailed-python-signup), then open the [Crawlora console](https://crawlora.net/app?utm_source=pypi&utm_medium=referral&utm_campaign=platform-clients&utm_content=grailed-python-console) for API-key setup. Set your key in the shell before running the client:

```sh
export CRAWLORA_API_KEY="your-crawlora-api-key"
```

## Use

Save this example as `example.py`, then run `python example.py` after installing the package and setting your API key.

```python
import os

from crawlora_grailed import GrailedClient

api_key = os.environ.get("CRAWLORA_API_KEY")
if not api_key:
    raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")

with GrailedClient(api_key=api_key) as client:
    result_1 = client.search(q='denim jacket', limit=3)
    print(result_1)
    result_2 = client.categories()
    print(result_2)
```

The package also exports `Client` as an alias for `GrailedClient`. Operation
methods are available directly in snake_case and through the `grailed`
group. The async package client is `AsyncGrailedClient`; see the [online
endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-grailed/blob/main/docs/usage.md) and [runnable example](https://github.com/Crawlora-org/crawlora-grailed/blob/main/examples/python.py).

### Async usage

The package also exports `AsyncClient` for asynchronous requests:

```python
import asyncio
import os

from crawlora_grailed import AsyncClient

async def main():
    api_key = os.environ.get("CRAWLORA_API_KEY")
    if not api_key:
        raise RuntimeError("Set CRAWLORA_API_KEY before running this example.")
    async with AsyncClient(api_key=api_key) as client:
        result_1 = await client.search(q='denim jacket', limit=3)
        print(result_1)

asyncio.run(main())
```

See the [runnable example](https://github.com/Crawlora-org/crawlora-grailed/blob/main/examples/python.py) for a complete usage example.

## Supported Grailed API endpoints

This package exposes every route below through direct snake_case methods and the `grailed` group. See the [endpoint and parameter reference](https://github.com/Crawlora-org/crawlora-grailed/blob/main/docs/usage.md) for complete input details.

| Method | Endpoint | API operation | Description |
| --- | --- | --- | --- |
| `GET` | `/grailed/categories` | `grailed-categories` | List Grailed's facet taxonomy |
| `GET` | `/grailed/collection` | `grailed-collection` | Get one Grailed curated collection's listings |
| `GET` | `/grailed/collections` | `grailed-collections` | List Grailed's curated homepage collections |
| `GET` | `/grailed/designers` | `grailed-designers` | List or search Grailed's designer/brand taxonomy |
| `GET` | `/grailed/listing` | `grailed-listing` | Get a Grailed listing |
| `GET` | `/grailed/search` | `grailed-search` | Search or browse Grailed active listings |
| `GET` | `/grailed/seller` | `grailed-seller` | Get a Grailed seller's profile and active listings |
| `GET` | `/grailed/seller-reviews` | `grailed-seller-reviews` | Get a Grailed seller's buyer feedback |
| `GET` | `/grailed/similar-listings` | `grailed-similar-listings` | Get listings similar to a Grailed listing |
| `GET` | `/grailed/sold-listings` | `grailed-sold-listings` | Search Grailed sold listings (sale price history) |
| `GET` | `/grailed/suggest` | `grailed-suggest` | Grailed search-box typeahead suggestions |

## Configuration

Pass your key through `api_key` or read `CRAWLORA_API_KEY` from the environment.
Keep credentials out of source control and logs. Requests go to Crawlora's
hosted API.
