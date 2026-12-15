# Grailed API endpoint reference and client usage

This reference lists all 11 public Grailed API endpoints exposed by the JavaScript/TypeScript, Python, Go, Ruby, Java, PHP, and Rust clients, including the `@crawlora-org/grailed`, `crawlora-grailed`, and `crawlora-grailed` packages. The clients call Crawlora's hosted API. Set `CRAWLORA_API_KEY` to a key for your Crawlora account before making requests. Service usage is billed under that account. These clients do not run a browser or scrape Grailed locally; Crawlora is independent from and not endorsed by Grailed or its owners.

The package tracks the public API contract revision `sha256:b3c636cf9040c6f29797a12677e82b15f1806137e2859c5443573bb74f17bdaa` bundled with release `0.1.0`. Maintainers can preview daily contract updates with the repository's `Sync live API contract` workflow; unchanged contracts do not produce package releases.

All language packages expose the selected public API operations in the bundled contract. JavaScript uses camelCase methods, Python and Rust use snake_case methods. JavaScript, Python, and Rust methods are grouped under `grailed`; Rust uses typed parameter structs and returns the complete HTTP response.

## Examples

The checked-in examples discover current entities or feeds before making the related requests, using parameter names and values supported by the API contract:

- [JavaScript](../examples/javascript.mjs)
- [Python](../examples/python.py)
- [Rust](../rust/examples/quick_start.rs)



## Complete operation reference

Required and optional parameter names below come from this package's generated OpenAPI contract. Path parameters are passed alongside query and body values in the same method argument object/keywords.

| JavaScript | Python | Rust | Endpoint | Parameters | Description |
| --- | --- | --- | --- | --- | --- |
| `categories` | `categories` | `grailed.categories` | `GET /grailed/categories` | — | List Grailed's facet taxonomy |
| `collection` | `collection` | `grailed.collection` | `GET /grailed/collection` | `id` (query, required) | Get one Grailed curated collection's listings |
| `collections` | `collections` | `grailed.collections` | `GET /grailed/collections` | — | List Grailed's curated homepage collections |
| `designers` | `designers` | `grailed.designers` | `GET /grailed/designers` | `q` (query, optional), `page` (query, optional), `limit` (query, optional) | List or search Grailed's designer/brand taxonomy |
| `listing` | `listing` | `grailed.listing` | `GET /grailed/listing` | `id` (query, required) | Get a Grailed listing |
| `search` | `search` | `grailed.search` | `GET /grailed/search` | `q` (query, optional), `designer` (query, optional), `department` (query, optional; values: `menswear`, `womenswear`), `category` (query, optional), `size` (query, optional), `color` (query, optional), `condition` (query, optional; values: `is_new`, `is_gently_used`, `is_used`, `is_worn`, `is_not_specified`), `min_price` (query, optional), `max_price` (query, optional), `sort` (query, optional; values: `heat`, `heat_recency`, `followers`, `newest`, `price_asc`, `price_desc`, `recently_updated`, `quality`), `page` (query, optional), `limit` (query, optional) | Search or browse Grailed active listings |
| `seller` | `seller` | `grailed.seller` | `GET /grailed/seller` | `username` (query, required), `page` (query, optional), `limit` (query, optional) | Get a Grailed seller's profile and active listings |
| `sellerReviews` | `seller_reviews` | `grailed.seller_reviews` | `GET /grailed/seller-reviews` | `username` (query, required), `page` (query, optional) | Get a Grailed seller's buyer feedback |
| `similarListings` | `similar_listings` | `grailed.similar_listings` | `GET /grailed/similar-listings` | `id` (query, required), `limit` (query, optional) | Get listings similar to a Grailed listing |
| `soldListings` | `sold_listings` | `grailed.sold_listings` | `GET /grailed/sold-listings` | `q` (query, optional), `designer` (query, optional), `department` (query, optional; values: `menswear`, `womenswear`), `category` (query, optional), `size` (query, optional), `color` (query, optional), `condition` (query, optional; values: `is_new`, `is_gently_used`, `is_used`, `is_worn`, `is_not_specified`), `min_price` (query, optional), `max_price` (query, optional), `sort` (query, optional; values: `recent`, `price_asc`, `price_desc`), `page` (query, optional), `limit` (query, optional) | Search Grailed sold listings (sale price history) |
| `suggest` | `suggest` | `grailed.suggest` | `GET /grailed/suggest` | `q` (query, required) | Grailed search-box typeahead suggestions |

## Client forms

- JavaScript: import `GrailedClient` (also exported as `Client`) from `@crawlora-org/grailed`; use `new GrailedClient({ apiKey })` and `await client.method({ ... })`.
- Python: import `GrailedClient` (also exported as `Client`) from `crawlora_grailed`; use `with GrailedClient(api_key=...) as client` and `client.method(...)`.
- Python async class: `AsyncGrailedClient`, used with `async with` and `await`.
- Rust: add `crawlora-grailed` with Cargo; import `Client` and the generated operation parameter struct, then call `client.grailed.<snake_case_method>(params).await`. See the [Rust example](https://github.com/Crawlora-org/crawlora-grailed/blob/main/rust/examples/quick_start.rs).

See the package READMEs for installation details. Keep API keys in environment variables or a secret store; do not commit them.
